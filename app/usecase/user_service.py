from motor.motor_asyncio import AsyncIOMotorClient
from app.core.security import hash_password, verify_password, create_access_token
from app.models.user_model import UserCreate
from app.core.config import MONGO_URI, DB_NAME

client = AsyncIOMotorClient(MONGO_URI)
db = client[DB_NAME]
users_collection = db["users"]

class UserService:
    @staticmethod
    async def register_user(user: UserCreate):
        existing = await users_collection.find_one({"email": user.email})
        if existing:
            raise ValueError("User already exists")
        hashed = hash_password(user.password)
        await users_collection.insert_one({"email": user.email, "hashed_password": hashed})
        return {"message": "User registered"}

    @staticmethod
    async def login_user(email: str, password: str):
        user = await users_collection.find_one({"email": email})
        if not user or not verify_password(password, user["hashed_password"]):
            raise ValueError("Invalid credentials")
        token = create_access_token({"sub": email})
        return {"access_token": token, "token_type": "bearer"}

    @staticmethod
    async def get_user_by_email(email: str):
        return await users_collection.find_one({"email": email})
