from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017/ai_document_store")

client = AsyncIOMotorClient(MONGODB_URI)
db = client.get_database() # Lấy tự động tên DB từ URI
documents_collection = db["documents"]
users_collection = db["users"]
