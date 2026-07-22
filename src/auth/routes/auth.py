from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from src.shared.database import get_db
from src.auth.services.auth import auth_service
from src.auth.schemas.auth import (
    UserRegister, 
    UserLogin, 
    UserResponse, 
    TokenResponse, 
    TokenVerifyResponse
)

router = APIRouter()

# OAuth2 scheme for token authentication
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserRegister, db: AsyncSession = Depends(get_db)):
    """
    Register a new user.
    """
    user = await auth_service.register_user(user_data, db)
    return user


@router.post("/login", response_model=TokenResponse)
async def login(form_data: UserLogin , db: AsyncSession = Depends(get_db)):
    """
    Login user and return access token.
    """
    login_data = UserLogin(email=form_data.email, password=form_data.password)
    token_data = await auth_service.login_user(login_data, db)
    return token_data


@router.get("/me", response_model=UserResponse)
async def get_current_user(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)):
    """
    Get current authenticated user.
    """
    user = await auth_service.get_current_user(token, db)
    return user


@router.post("/verify-token", response_model=TokenVerifyResponse)
async def verify_token_endpoint(token: str):
    """
    Verify if a token is valid.
    """
    token_data = auth_service.verify_token(token)
    return TokenVerifyResponse(**token_data)

@router.post("/logout", status_code=status.HTTP_200_OK )
async def logout(token : str = Depends(oauth2_scheme)):
    return {"message": "Logged out successfully"}