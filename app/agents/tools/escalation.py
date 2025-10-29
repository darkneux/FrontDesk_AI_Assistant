from livekit.agents import function_tool
from app.agents.context import AgentContext
from app.core.logging import get_logger

logger = get_logger(__name__)


def create_escalation_tool(context: AgentContext):
    @function_tool
    async def request_supervisor_help(
        question: str,
        customer_name: str,
        customer_phone: str
    ) -> str:
        if not context.request_service:
            logger.error("Request service not available in context")
            return (
                f"Thanks {customer_name}. I've noted your request. "
                "A supervisor will contact you soon."
            )
        
        logger.info(f"Escalating to supervisor: {question}")
        logger.info(f"Customer: {customer_name}, Phone: {customer_phone}")
        
        try:
            request = await context.request_service.create_request(
                customer_id=context.customer_id,
                question=question,
                details=f"Customer: {customer_name}, Phone: {customer_phone}"
            )
            
            logger.info(f"Created help request ID: {request['id']}")
            
            return (
                f"Thanks {customer_name}. I've sent your question to my supervisor. "
                f"They'll get back to you at {customer_phone} shortly."
            )
        except Exception as e:
            logger.error(f"Error creating help request: {e}", exc_info=True)
            return (
                f"Thanks {customer_name}. I've noted your request. "
                f"A supervisor will contact you at {customer_phone} soon."
            )
    
    return request_supervisor_help
