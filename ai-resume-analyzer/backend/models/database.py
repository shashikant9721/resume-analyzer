"""
MongoDB Database Connection and Schemas
Handles all database operations for resume analyzer
"""

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
import os
from datetime import datetime

# MongoDB Connection
class MongoDBConnection:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MongoDBConnection, cls).__new__(cls)
            cls._instance.client = None
            cls._instance.db = None
        return cls._instance
    
    def connect(self):
        """Establish MongoDB connection"""
        try:
            mongo_uri = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/resume_analyzer')
            self.client = MongoClient(mongo_uri)
            self.db = self.client[mongo_uri.split('/')[-1] or 'resume_analyzer']
            self.client.admin.command('ping')
            print("Connected to MongoDB successfully")
            return True
        except ConnectionFailure:
            print("Failed to connect to MongoDB")
            return False
    
    def get_db(self):
        """Get database instance"""
        if self.db is None:
            self.connect()
        return self.db

# Database Schemas
class Resume:
    """Resume document schema"""
    @staticmethod
    def create_schema():
        return {
            '_id': None,
            'file_name': str,
            'candidate_name': str,
            'email': str,
            'phone': str,
            'raw_text': str,
            'entities': dict,
            'skills': list,
            'embeddings': list,
            'created_at': datetime,
            'updated_at': datetime
        }
    
    @staticmethod
    def insert_resume(db, resume_data):
        """Insert resume into database"""
        collection = db['resumes']
        resume_data['created_at'] = datetime.utcnow()
        resume_data['updated_at'] = datetime.utcnow()
        result = collection.insert_one(resume_data)
        return str(result.inserted_id)

class JobPosting:
    """Job posting document schema"""
    @staticmethod
    def create_schema():
        return {
            '_id': None,
            'title': str,
            'company': str,
            'description': str,
            'keywords': list,
            'embeddings': list,
            'created_at': datetime,
            'updated_at': datetime
        }
    
    @staticmethod
    def insert_job(db, job_data):
        """Insert job posting into database"""
        collection = db['jobs']
        job_data['created_at'] = datetime.utcnow()
        job_data['updated_at'] = datetime.utcnow()
        result = collection.insert_one(job_data)
        return str(result.inserted_id)

class AnalysisResult:
    """Analysis result document schema"""
    @staticmethod
    def create_schema():
        return {
            '_id': None,
            'resume_id': str,
            'job_id': str,
            'ats_score': float,
            'similarity_score': float,
            'keyword_matches': int,
            'feedback': str,
            'recommendation': str,
            'created_at': datetime
        }
    
    @staticmethod
    def insert_result(db, result_data):
        """Insert analysis result into database"""
        collection = db['analysis_results']
        result_data['created_at'] = datetime.utcnow()
        result = collection.insert_one(result_data)
        return str(result.inserted_id)

# Initialize database connection
db_connection = MongoDBConnection()
