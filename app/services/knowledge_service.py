from typing import List, Optional

from app.repositories.knowledge_repository import KnowledgeBaseRepository
from app.core.exceptions import NotFoundError, DuplicateEntryError, ValidationError
from app.core.cache import CacheService
from app.models.knowledge import KnowledgeBaseEntry


class KnowledgeBaseService:
    def __init__(
        self,
        repository: KnowledgeBaseRepository,
        cache_service: CacheService
    ):
        self.repository = repository
        self.cache = cache_service
    
    async def create_entry(self, question: str, answer: str, source: str = "manual") -> dict:
        if not question or not question.strip():
            raise ValidationError("Question is required")
        if not answer or not answer.strip():
            raise ValidationError("Answer is required")
        
        existing = await self.repository.find_by_question(question.strip())
        if existing:
            raise DuplicateEntryError("Question already exists in knowledge base")
        
        if source not in ["manual", "ai"]:
            source = "manual"
        
        entry = await self.repository.create(
            question=question.strip(),
            answer=answer.strip(),
            source=source
        )
        
        await self.repository.session.commit()
        await self.cache.delete_pattern("knowledge_base:*")
        
        return {
            "id": entry.id,
            "question": entry.question,
            "answer": entry.answer,
            "source": getattr(entry, "source", "manual"),
            "created_at": entry.created_at.isoformat(),
            "updated_at": entry.updated_at.isoformat()
        }
    
    async def get_entry(self, entry_id: int) -> dict:
        cache_key = f"knowledge_base:entry:{entry_id}"
        
        cached = await self.cache.get(cache_key)
        if cached:
            return cached
        
        entry = await self.repository.get_by_id(entry_id)
        if not entry:
            raise NotFoundError("Knowledge base entry", str(entry_id))
        
        result = {
            "id": entry.id,
            "question": entry.question,
            "answer": entry.answer,
            "source": getattr(entry, "source", "manual"),
            "created_at": entry.created_at.isoformat(),
            "updated_at": entry.updated_at.isoformat()
        }
        
        await self.cache.set(cache_key, result)
        
        return result
    
    async def search(self, query: str, limit: int = 10) -> List[dict]:
        if not query or len(query.strip()) < 2:
            return []
        
        cache_key = f"knowledge_base:search:{query}:{limit}"
        
        cached = await self.cache.get(cache_key)
        if cached:
            return cached
        
        entries = await self.repository.search(query.strip(), limit=limit)
        
        results = [{
            "id": entry.id,
            "question": entry.question,
            "answer": entry.answer,
            "source": getattr(entry, "source", "manual"),
            "created_at": entry.created_at.isoformat()
        } for entry in entries]
        
        await self.cache.set(cache_key, results, ttl=300)
        
        return results
    
    async def update_entry(self, entry_id: int, question: str, answer: str) -> dict:
        if not question or not question.strip():
            raise ValidationError("Question is required")
        if not answer or not answer.strip():
            raise ValidationError("Answer is required")
        
        entry = await self.repository.get_by_id(entry_id)
        if not entry:
            raise NotFoundError("Knowledge base entry", str(entry_id))
        
        if entry.question.lower() != question.strip().lower():
            existing = await self.repository.find_by_question(question.strip())
            if existing and existing.id != entry_id:
                raise DuplicateEntryError("Question already exists")
        
        updated = await self.repository.update(
            entry_id,
            question=question.strip(),
            answer=answer.strip()
        )
        
        await self.repository.session.commit()
        await self.cache.delete_pattern("knowledge_base:*")
        
        return {
            "id": updated.id,
            "question": updated.question,
            "answer": updated.answer,
            "source": getattr(updated, "source", "manual"),
            "created_at": updated.created_at.isoformat(),
            "updated_at": updated.updated_at.isoformat()
        }
    
    async def delete_entry(self, entry_id: int) -> bool:
        entry = await self.repository.get_by_id(entry_id)
        if not entry:
            raise NotFoundError("Knowledge base entry", str(entry_id))
        
        success = await self.repository.delete(entry_id)
        
        if success:
            await self.cache.delete_pattern("knowledge_base:*")
        
        return success
    
    async def get_all(self, skip: int = 0, limit: int = 100) -> List[dict]:
        entries = await self.repository.get_all(skip=skip, limit=limit)
        
        return [{
            "id": entry.id,
            "question": entry.question,
            "answer": entry.answer,
            "source": getattr(entry, "source", "manual"),
            "created_at": entry.created_at.isoformat(),
            "updated_at": entry.updated_at.isoformat()
        } for entry in entries]
