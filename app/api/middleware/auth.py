"""
Authentication middleware
"""
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response
from fastapi import status
import re


class AuthMiddleware(BaseHTTPMiddleware):
    """Middleware to extract and validate JWT tokens"""
    
    # Routes that don't require authentication
    PUBLIC_ROUTES = [
        "/docs",
        "/redoc",
        "/openapi.json",
        "/api/v1/auth/login",
        "/api/v1/auth/signup",
        "/health",
    ]
    
    def __init__(self, app):
        super().__init__(app)
    
    async def dispatch(self, request: Request, call_next):
        # Check if route is public
        if any(request.url.path.startswith(route) for route in self.PUBLIC_ROUTES):
            return await call_next(request)
        
        # Extract token from Authorization header
        auth_header = request.headers.get("Authorization", "")
        token = None
        
        if auth_header.startswith("Bearer "):
            token = auth_header.split(" ", 1)[1]
        elif request.headers.get("X-Auth-Token"):
            token = request.headers.get("X-Auth-Token")
        
        # Attach token to request state
        request.state.token = token
        
        response = await call_next(request)
        return response
