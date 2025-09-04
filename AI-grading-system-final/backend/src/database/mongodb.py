import os
from pymongo import MongoClient
from pymongo.database import Database
from pymongo.collection import Collection
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# MongoDB connection configuration
MONGODB_URI = os.getenv(
    'MONGODB_URI',
    'mongodb+srv://your-username:your-password@cluster0.mongodb.net/ai-grading-system?retryWrites=true&w=majority'
)
DATABASE_NAME = os.getenv('DATABASE_NAME', 'ai-grading-system-dynamic')

class MongoDB:
    def __init__(self):
        self.client: MongoClient | None = None
        self.db: Database | None = None

    def connect(self):
        """Connect to MongoDB Atlas"""
        try:
            self.client = MongoClient(MONGODB_URI)
            self.db = self.client[DATABASE_NAME]
            # Test the connection
            self.client.admin.command('ping')
            print('✅ Connected to MongoDB successfully')
        except Exception as error:
            print(f'❌ Failed to connect to MongoDB: {error}')
            # For development, continue without MongoDB
            self.client = None
            self.db = None

    def get_database(self) -> Database:
        """Return the connected database instance"""
        if self.db is None:
            raise Exception('Database not connected. Call connect() first.')
        return self.db

    def get_collection(self, name: str) -> Collection:
        """Return a specific collection from the database"""
        return self.get_database()[name]

    def disconnect(self):
        """Close the MongoDB connection"""
        if self.client:
            self.client.close()
            self.client = None
            self.db = None
            print('🔌 Disconnected from MongoDB')

# Singleton instance
mongodb = MongoDB()

# Initialize database connection
def init_db():
    mongodb.connect()

# Get the singleton instance
def get_db():
    return mongodb

# Collection helpers
def get_users_collection():
    return mongodb.get_collection('users')

def get_papers_collection():
    return mongodb.get_collection('papers')

def get_grading_results_collection():
    return mongodb.get_collection('grading_results')

def get_question_banks_collection():
    return mongodb.get_collection('question_banks')
