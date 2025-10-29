from typing import Dict
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.request import HelpRequest, RequestStatus


class AnalyticsService:
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def get_response_time_breakdown(self) -> Dict[str, int]:
        # Query for resolved requests - include both RESOLVED and DELIVERED status
        from sqlalchemy import or_
        import logging
        from datetime import datetime, timezone
        
        logger = logging.getLogger(__name__)
        
        # Get all resolved/delivered requests
        result = await self.session.execute(
            select(HelpRequest)
            .where(
                or_(
                    HelpRequest.status == RequestStatus.RESOLVED,
                    HelpRequest.status == RequestStatus.DELIVERED
                )
            )
        )
        all_resolved = result.scalars().all()
        
        # Log for debugging - use info level so it shows up
        logger.info(f"Analytics: Found {len(all_resolved)} requests with RESOLVED/DELIVERED status")
        
        breakdown = {
            "0-5min": 0,
            "5-15min": 0,
            "15-30min": 0,
            "30min+": 0
        }
        
        # Process requests - handle missing timestamps gracefully
        processed_count = 0
        skipped_count = 0
        
        for req in all_resolved:
            # Get created_at (from TimestampMixin) and resolved_at
            created_at = req.created_at
            resolved_at = req.resolved_at
            
            # If resolved_at is missing but status is RESOLVED/DELIVERED, 
            # use updated_at as fallback, or skip if neither exists
            if not resolved_at:
                if hasattr(req, 'updated_at') and req.updated_at:
                    resolved_at = req.updated_at
                    logger.info(f"Request {req.id}: Using updated_at as resolved_at fallback")
                else:
                    logger.warning(f"Request {req.id}: Missing resolved_at and updated_at, skipping")
                    skipped_count += 1
                    continue
            
            # Ensure created_at exists (should always exist from TimestampMixin)
            if not created_at:
                logger.warning(f"Request {req.id}: Missing created_at, skipping")
                skipped_count += 1
                continue
            
            # Ensure both timestamps are timezone-aware
            if created_at.tzinfo is None:
                created_at = created_at.replace(tzinfo=timezone.utc)
            if resolved_at.tzinfo is None:
                resolved_at = resolved_at.replace(tzinfo=timezone.utc)
            
            # Calculate response time in minutes
            try:
                response_time = (resolved_at - created_at).total_seconds() / 60
                
                # Handle negative time (shouldn't happen, but just in case)
                if response_time < 0:
                    logger.warning(f"Request {req.id}: Negative response time ({response_time:.2f} min), using 0")
                    response_time = 0
                
                # Categorize into buckets
                if response_time <= 5:
                    breakdown["0-5min"] += 1
                elif response_time <= 15:
                    breakdown["5-15min"] += 1
                elif response_time <= 30:
                    breakdown["15-30min"] += 1
                else:
                    breakdown["30min+"] += 1
                
                processed_count += 1
                logger.debug(f"Request {req.id}: {response_time:.2f} min -> bucket calculated")
                
            except Exception as e:
                logger.error(f"Request {req.id}: Error calculating response time: {e}")
                skipped_count += 1
        
        logger.info(f"Analytics: Processed {processed_count} requests, skipped {skipped_count}")
        logger.info(f"Analytics: Breakdown = {breakdown}")
        
        return breakdown
