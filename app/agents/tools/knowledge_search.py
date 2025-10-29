from livekit.agents import function_tool
from app.agents.context import AgentContext
from app.core.logging import get_logger

logger = get_logger(__name__)


def create_search_tool(context: AgentContext):
    @function_tool
    async def search_knowledge_base(question: str) -> str:
        if not context.knowledge_service:
            logger.error("Knowledge service not available in context")
            return "I couldn't find that information. Let me ask my supervisor."
        
        logger.info(f"Searching KB for: {question}")
        
        try:
            results = await context.knowledge_service.search(question, limit=1)
            
            if results:
                answer = results[0]["answer"]
                logger.info(f"Found answer in KB: {answer[:50]}...")
                return answer
            else:
                logger.warning("No answer found, escalating to supervisor")
                return "I couldn't find that information in my knowledge base. Let me ask my supervisor."
        except Exception as e:
            logger.error(f"Error searching knowledge base: {e}", exc_info=True)
            return "I'm having trouble finding that information. Let me ask my supervisor."
    
    return search_knowledge_base
