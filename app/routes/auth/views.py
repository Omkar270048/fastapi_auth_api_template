from sqlalchemy.orm import Session
from app.database.models import User
from app.routes.auth.schema import UserRegisterSchema, UserLoginSchema
from app.utils.jwt_handle import create_access_token, create_refresh_token, decode_token, hash_password, verify_password


class AuthView:
    def __init__(self, db: Session):
        self.db = db

    def register_user(self, data: UserRegisterSchema) -> User:
        """Handles user creation and password hashing."""
        # 1. Check if email already exists
        if self.db.query(User).filter(User.email == data.email).first():
            raise ValueError("Email is already registered.")

        # 2. Check if username already exists
        if self.db.query(User).filter(User.username == data.username).first():
            raise ValueError("Username is already taken.")

        # 3. Hash password
        hashed_pwd = hash_password(data.password)

        # 4. Save to Database
        new_user = User(
            username=data.username,
            email=data.email,
            password_hash=hashed_pwd
        )
        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)

        return new_user

    def login_user(self, data: UserLoginSchema) -> dict:
        """Validates credentials and returns Access & Refresh tokens."""
        # 1. Fetch user by email
        user = self.db.query(User).filter(User.email == data.email).first()

        # 2. Verify existence and password
        if not user or not verify_password(data.password, user.password_hash):
            raise ValueError("Invalid email or password.")

        # 3. Check active status
        if not user.is_active:
            raise ValueError("User account is inactive.")

        # 4. Generate Tokens
        token_payload = {"sub": str(user.id)}
        return {
            "access_token": create_access_token(data=token_payload),
            "refresh_token": create_refresh_token(data=token_payload),
            "token_type": "bearer"
        }

    def refresh_access_token(self, refresh_token_str: str) -> dict:
        """Generates a new access token using a valid refresh token."""
        # 1. Decode & Verify Token
        payload = decode_token(refresh_token_str)
        
        if payload.get("type") != "refresh":
            raise ValueError("Invalid token type. A refresh token is required.")

        user_id = payload.get("sub")

        # 2. Verify User Exists
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise ValueError("User associated with this token no longer exists.")

        # 3. Generate New Access Token
        new_access_token = create_access_token(data={"sub": str(user.id)})

        return {
            "access_token": new_access_token,
            "refresh_token": refresh_token_str,
            "token_type": "bearer"
        }

    def get_user_by_id(self, user_id: str) -> User:
        """Fetches user details by ID."""
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            raise ValueError("User not found.")
        return user