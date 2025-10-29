"""
Supervisor answer monitor - checks for new answers and delivers to customer
"""
import asyncio
from app.agents.context import AgentContext
from app.services.request_service import RequestService
from livekit.agents.voice import AgentSession
from app.core.logging import get_logger

logger = get_logger(__name__)


async def monitor_supervisor_answers(
    context: AgentContext,
    session: AgentSession
) -> None:
    """
    Monitor for supervisor answers and immediately relay them to customer via voice.
    
    Checks database every 2-3 seconds for new resolved requests.
    """
    if not context.request_service:
        logger.error("Request service not available for monitoring")
        return
    
    logger.info(f"🔄 Starting supervisor answer monitoring for {context.customer_id}")
    
    delivered_request_ids = set()
    
    try:
        while True:
            await asyncio.sleep(2)  # Check every 2 seconds
            
            try:
                # Get unresolved requests for this customer
                unresolved = await context.request_service.get_unresolved_for_customer(
                    context.customer_id
                )
                
                # Check for new answers
                for request in unresolved:
                    request_id = request["id"]
                    
                    # Skip if already delivered
                    if request_id in delivered_request_ids:
                        continue
                    
                    question = request["question_text"]
                    answer = request["supervisor_answer"]
                    
                    if not answer:
                        continue
                    
                    logger.info(
                        f"📢 New supervisor answer for request #{request_id}! "
                        f"Question: {question} | Answer: {answer[:50]}..."
                    )
                    
                    # Generate voice response
                    response_instruction = (
                        f"Speak this exactly to the customer, with no follow-up question: "
                        f"'Regarding your question about {question}, my supervisor says: {answer}.'"
                    )
                    
                    # Send the answer via voice
                    try:
                        session.generate_reply(instructions=response_instruction)
                        logger.info("✅ Delivered supervisor answer to customer via voice!")
                        delivered_request_ids.add(request_id)
                    except Exception as speak_err:
                        msg = str(speak_err)
                        logger.error(f"❌ Failed to deliver answer via voice: {msg}")
                        
                        # Stop monitoring if session closed
                        if any(keyword in msg.lower() for keyword in ['timed out', 'disconnect', 'cancelled']):
                            logger.warning("🛑 Stopping supervisor monitoring due to inactive session")
                            return
                        
            except Exception as e:
                logger.error(f"❌ Error in supervisor monitoring: {e}", exc_info=True)
                await asyncio.sleep(5)
                
    except asyncio.CancelledError:
        logger.info("Supervisor monitoring cancelled")
    except Exception as e:
        logger.error(f"Fatal error in supervisor monitoring: {e}", exc_info=True)
