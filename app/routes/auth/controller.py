from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.routes.auth.schema import (
    UserRegisterSchema,
    UserLoginSchema,
    UserResponseSchema,
    TokenResponseSchema,
    RefreshTokenRequestSchema
)
from app.routes.auth.views import AuthView
from app.utils.jwt_handle import decode_token
from app.database import get_db  # Import your database session dependency

auth_router = APIRouter(prefix="/auth", tags=["Authentication"])
security = HTTPBearer()


# Helper dependency to authenticate protected routes
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    try:
        payload = decode_token(token)
        if payload.get("type") != "access":
            raise HTTPException(status_code=401, detail="Invalid token type.")
        
        user_id = payload.get("sub")
        auth_view = AuthView(db=db)
        return auth_view.get_user_by_id(user_id=user_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))


# 1. Register Endpoint
@auth_router.post(
    "/register", 
    response_model=UserResponseSchema, 
    status_code=status.HTTP_201_CREATED
)
def register(payload: UserRegisterSchema, db: Session = Depends(get_db)):
    auth_view = AuthView(db=db)
    try:
        user = auth_view.register_user(data=payload)
        return user
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


# 2. Login Endpoint
@auth_router.post("/login", response_model=TokenResponseSchema)
def login(payload: UserLoginSchema, db: Session = Depends(get_db)):
    auth_view = AuthView(db=db)
    try:
        tokens = auth_view.login_user(data=payload)
        return tokens
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))


# 3. Refresh Token Endpoint
@auth_router.post("/refresh", response_model=TokenResponseSchema)
def refresh_token(payload: RefreshTokenRequestSchema, db: Session = Depends(get_db)):
    auth_view = AuthView(db=db)
    try:
        tokens = auth_view.refresh_access_token(refresh_token_str=payload.refresh_token)
        return tokens
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))


# 4. Protected Endpoint (Get Current User Profile)
@auth_router.get("/me", response_model=UserResponseSchema)
def get_me(current_user=Depends(get_current_user)):
    return current_user