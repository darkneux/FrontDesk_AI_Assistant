"""
Analytics routes
"""
from fastapi import APIRouter, Depends
from app.api.v1.dependencies import CurrentUser, get_analytics_service, AnalyticsService

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/response-time-breakdown")
async def get_response_time_breakdown(
    current_user: CurrentUser,
    analytics_service: AnalyticsService = Depends(get_analytics_service)
):
    """
    Get response time breakdown for resolved requests
    
    Returns a dictionary with response time buckets:
    - "0-5min": Number of requests resolved in 0-5 minutes
    - "5-15min": Number of requests resolved in 5-15 minutes
    - "15-30min": Number of requests resolved in 15-30 minutes
    - "30min+": Number of requests resolved in 30+ minutes
    """
    try:
        breakdown = await analytics_service.get_response_time_breakdown()
        return breakdown
    except Exception as e:
        # Log error and return empty breakdown
        import logging
        logger = logging.getLogger(__name__)
        logger.error(f"Error fetching response time breakdown: {str(e)}")
        return {
            "0-5min": 0,
            "5-15min": 0,
            "15-30min": 0,
            "30min+": 0
        }
