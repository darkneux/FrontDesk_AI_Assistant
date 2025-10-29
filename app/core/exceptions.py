from typing import Optional, Any, Dict


class BaseAPIException(Exception):
    def __init__(
        self,
        message: str = "An error occurred",
        status_code: int = 500,
        details: Optional[Dict[str, Any]] = None
    ):
        self.message = message
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class AuthenticationError(BaseAPIException):
    def __init__(self, message: str = "Authentication failed"):
        super().__init__(message, status_code=401)


class AuthorizationError(BaseAPIException):
    def __init__(self, message: str = "Insufficient permissions"):
        super().__init__(message, status_code=403)


class NotFoundError(BaseAPIException):
    def __init__(self, resource: str = "Resource", resource_id: Optional[str] = None):
        message = f"{resource} not found"
        if resource_id:
            message += f": {resource_id}"
        super().__init__(message, status_code=404)


class ValidationError(BaseAPIException):
    def __init__(self, message: str = "Validation failed", details: Optional[Dict] = None):
        super().__init__(message, status_code=400, details=details)


class DuplicateEntryError(BaseAPIException):
    def __init__(self, message: str = "Resource already exists"):
        super().__init__(message, status_code=409)


class DatabaseError(BaseAPIException):
    def __init__(self, message: str = "Database operation failed"):
        super().__init__(message, status_code=500)


class ServiceUnavailableError(BaseAPIException):
    def __init__(self, service: str = "Service", message: Optional[str] = None):
        if not message:
            message = f"{service} is currently unavailable"
        super().__init__(message, status_code=503)
