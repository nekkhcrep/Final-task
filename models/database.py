from sqlalchemy import Column, Integer, String, Float, ForeignKey, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
import os

# Create base class
Base = declarative_base()

class Student(Base):
    """Student model"""
    __tablename__ = 'students'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer)
    gender = Column(String(10))
    student_id = Column(String(20), unique=True, nullable=False)
    
    # Relationship definition
    scores = relationship('Score', back_populates='student', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"<Student(id={self.id}, name='{self.name}', student_id='{self.student_id}')>"


class Score(Base):
    """Score model"""
    __tablename__ = 'scores'
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey('students.id'), nullable=False)
    course = Column(String(100), nullable=False)
    score = Column(Float, nullable=False)
    semester = Column(String(20))
    
    # Relationship definition
    student = relationship('Student', back_populates='scores')
    
    def __repr__(self):
        return f"<Score(id={self.id}, course='{self.course}', score={self.score})>"


class DatabaseManager:
    """Database manager"""
    
    def __init__(self, db_path='sqlite:///data.db'):
        """Initialize database connection"""
        self.engine = create_engine(db_path)
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
    
    def create_tables(self):
        """Create all tables"""
        Base.metadata.create_all(bind=self.engine)
    
    def get_db(self):
        """Get database session context manager"""
        db = self.SessionLocal()
        try:
            yield db
        finally:
            db.close()


# Default database manager instance
db_manager = DatabaseManager()