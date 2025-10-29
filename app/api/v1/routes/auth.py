"""
Authentication routes
"""
from typing import List
from fastapi import APIRouter, Depends, status, Query
from app.api.v1.schemas.auth import (
    LoginRequest, LoginResponse, SignupRequest, SignupResponse,
    UserResponse, UserApprovalRequest
)
from app.api.v1.dependencies import (
    get_auth_service, AuthService, CurrentUser, AdminUser,
    get_user_service, UserService
)
from app.core.exceptions import AuthenticationError

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=LoginResponse, status_code=status.HTTP_200_OK)
async def login(
    credentials: LoginRequest,
    auth_service: AuthService = Depends(get_auth_service)
):
    """
    User login endpoint
    
    Returns access and refresh tokens on successful authentication
    """
    try:
        user_dict, access_token, refresh_token = await auth_service.authenticate(
            credentials.username,
            credentials.password
        )
        
        return LoginResponse(
            success=True,
            message="Login successful",
            data=user_dict,
            access_token=access_token,
            refresh_token=refresh_token
        )
    except AuthenticationError as e:
        raise AuthenticationError(str(e))


@router.post("/signup", response_model=SignupResponse, status_code=status.HTTP_201_CREATED)
async def signup(
    data: SignupRequest,
    user_service: UserService = Depends(get_user_service)
):
    """
    Register a new user (requires admin approval)
    """
    user = await user_service.register_user(
        data.username,
        data.email,
        data.password,
        data.full_name
    )
    
    return SignupResponse(
        success=True,
        message="Registration successful. Please wait for admin approval.",
        user_id=user["id"]
    )


@router.get("/me")
async def get_current_user(
    current_user: CurrentUser
):
    """
    Get current authenticated user information
    """
    return {
        "id": current_user["id"],
        "username": current_user["username"],
        "email": current_user.get("email", ""),
        "full_name": current_user.get("full_name", ""),
        "role": current_user.get("role", "supervisor")
    }


@router.get("/users", response_model=List[UserResponse])
async def get_all_users(
    current_user: CurrentUser,
    role: str = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    user_service: UserService = Depends(get_user_service)
):
    """
    Get all users (admin only, or supervisors can see other supervisors)
    """
    from app.models.user import UserRole
    
    user_role = UserRole(role) if role else None
    users = await user_service.get_all_users(user_role, skip=skip, limit=limit)
    
    return users


@router.get("/users/pending", response_model=List[UserResponse])
async def get_pending_users(
    admin_user: AdminUser,  # Admin only
    user_service: UserService = Depends(get_user_service)
):
    """
    Get all pending user registrations (admin only)
    """
    users = await user_service.get_pending_users()
    
    return users


@router.post("/users/{user_id}/approve", response_model=UserResponse)
async def approve_user(
    user_id: int,
    data: UserApprovalRequest,
    admin_user: AdminUser,  # Admin only
    user_service: UserService = Depends(get_user_service)
):
    """
    Approve or reject a pending user (admin only)
    """
    approved = data.status == "approved"
    user = await user_service.approve_user(user_id, approved)
    
    # Get full user data with stats
    full_user = await user_service.user_repository.get_by_id(user_id)
    if not full_user:
        from app.core.exceptions import NotFoundError
        raise NotFoundError("User", str(user_id))
    
    stats = await user_service._get_user_stats(user_id)
    
    return UserResponse(
        id=full_user.id,
        username=full_user.username,
        email=full_user.email,
        full_name=full_user.full_name,
        role=full_user.role.value,
        status=full_user.status.value,
        created_at=full_user.created_at.isoformat(),
        active_tickets=stats.get("active_tickets", 0),
        resolved_today=stats.get("resolved_today", 0)
    )
