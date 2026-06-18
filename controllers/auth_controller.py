from fastapi import APIRouter, Depends,status
from sqlalchemy.orm import Session

from config.database import get_db
from schemas.user_schema import UserCreate, UserResponse, LoginRequest, Token
from services.auth_services import AuthService
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(
    prefix="/auth",
    tags=["auth"]
    )




@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.register(user_data)

@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    service = AuthService(db)

    login_data = LoginRequest(
        email=form_data.username,
        password=form_data.password
    )

    return service.login(login_data)