import asyncio
from datetime import datetime

from dotenv import load_dotenv
from livekit.agents import AutoSubscribe, JobContext, WorkerOptions, cli
from livekit.agents.voice import Agent, AgentSession
from livekit.plugins import google

from app.core.config import get_settings
from app.core.database import AsyncSessionLocal
from app.core.logging import setup_logging, get_logger
from app.agents.context import AgentContext
from app.agents.tools.knowledge_search import create_search_tool
from app.agents.tools.escalation import create_escalation_tool
from app.agents.monitors.supervisor_monitor import monitor_supervisor_answers
from app.services.knowledge_service import KnowledgeBaseService
from app.services.request_service import RequestService
from app.repositories.knowledge_repository import KnowledgeBaseRepository
from app.repositories.request_repository import RequestRepository
from app.core.cache import get_cache_service

load_dotenv()
setup_logging()
logger = get_logger(__name__)
settings = get_settings()


def get_agent_instructions() -> str:
    from app.core.business_config import BusinessConfigFactory
    from app.agents.prompt_builder import AgentPromptBuilder
    
    config = BusinessConfigFactory.load_from_env()
    prompt_builder = AgentPromptBuilder.from_config(config)
    
    return prompt_builder.build()


async def entrypoint(ctx: JobContext):
    missing = []
    if not settings.LIVEKIT_URL:
        missing.append("LIVEKIT_URL")
    if not settings.LIVEKIT_API_KEY:
        missing.append("LIVEKIT_API_KEY")
    if not settings.LIVEKIT_API_SECRET:
        missing.append("LIVEKIT_API_SECRET")
    if not settings.GOOGLE_API_KEY:
        missing.append("GOOGLE_API_KEY")
    
    if missing:
        raise RuntimeError(f"Missing environment variables: {', '.join(missing)}")
    
    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)
    logger.info(f"Agent joined room: {ctx.room.name}")
    
    participant = await ctx.wait_for_participant()
    customer_id = participant.identity
    
    context = AgentContext(
        customer_id=customer_id,
        session_id=ctx.room.name,
        room_name=ctx.room.name,
        start_time=datetime.utcnow()
    )
    
    logger.info(f"Customer connected: {customer_id}")
    
    async with AsyncSessionLocal() as db_session:
        knowledge_repo = KnowledgeBaseRepository(db_session)
        request_repo = RequestRepository(db_session)
        
        cache_service = await get_cache_service()
        knowledge_service = KnowledgeBaseService(knowledge_repo, cache_service)
        request_service = RequestService(request_repo)
        
        context.knowledge_service = knowledge_service
        context.request_service = request_service
        
        search_tool = create_search_tool(context)
        escalation_tool = create_escalation_tool(context)
        
        instructions = get_agent_instructions()
        logger.info("Agent instructions loaded from business configuration")
        
        agent = Agent(
            instructions=instructions,
            tools=[search_tool, escalation_tool]
        )
        
        session = AgentSession(
            llm=google.realtime.RealtimeModel(
                model="gemini-2.0-flash-exp",
                voice="Puck"
            )
        )
        
        logger.info("Voice assistant session created with Gemini Multimodal Live API")
        
        monitor_task = asyncio.create_task(
            monitor_supervisor_answers(context, session)
        )
        logger.info(f"Supervisor answer monitoring started for {customer_id}")
        
        await session.start(agent=agent, room=ctx.room)
        logger.info("Voice agent session started successfully")
        
        from app.core.business_config import BusinessConfigFactory
        from app.agents.greeting_manager import GreetingManager
        
        business_config = BusinessConfigFactory.load_from_env()
        greeting_manager = GreetingManager.create_default()
        greeting = greeting_manager.get_greeting(business_config)
        
        greeting_instruction = (
            f"Greet the customer professionally and warmly. Say this greeting exactly: '{greeting}'. "
            f"Use a clear, professional, and friendly voice tone. Sound confident and ready to assist."
        )
        session.generate_reply(instructions=greeting_instruction)
        logger.info(f"Greeting customer: {greeting[:50]}...")
        
        try:
            await monitor_task
        except asyncio.CancelledError:
            logger.info("Agent session ended")
        finally:
            monitor_task.cancel()
            logger.info(f"Session ended for customer: {customer_id}")


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
