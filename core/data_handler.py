import pandas as pd
import numpy as np
from typing import List, Dict, Any, Generator
from sqlalchemy.orm import Session
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class DataLoader:
    """Data Loader"""
    
    @staticmethod
    def load_csv(file_path: str, **kwargs) -> pd.DataFrame:
        """Load CSV file"""
        try:
            logger.info(f"Loading CSV file: {file_path}")
            df = pd.read_csv(file_path, **kwargs)
            logger.info(f"Successfully loaded {len(df)} records")
            return df
        except Exception as e:
            logger.error(f"Failed to load CSV file: {e}")
            raise
    
    @staticmethod
    def save_to_csv(df: pd.DataFrame, file_path: str, **kwargs) -> None:
        """Save data to CSV file"""
        try:
            logger.info(f"Saving data to CSV file: {file_path}")
            # Ensure directory exists
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            df.to_csv(file_path, **kwargs)
            logger.info(f"Successfully saved {len(df)} records")
        except Exception as e:
            logger.error(f"Failed to save CSV file: {e}")
            raise


class DataProcessor:
    """Data Processor"""
    
    @staticmethod
    def filter_data(df: pd.DataFrame, condition) -> pd.DataFrame:
        """Filter data"""
        return df[condition]
    
    @staticmethod
    def transform_column(df: pd.DataFrame, column: str, func) -> pd.DataFrame:
        """Transform column data"""
        df_copy = df.copy()
        df_copy[column] = df_copy[column].apply(func)
        return df_copy
    
    @staticmethod
    def aggregate_data(df: pd.DataFrame, group_by: List[str], agg_dict: Dict[str, str]) -> pd.DataFrame:
        """Aggregate data"""
        return df.groupby(group_by).agg(agg_dict).reset_index()
    
    @staticmethod
    def clean_data(df: pd.DataFrame) -> pd.DataFrame:
        """Clean data"""
        # Remove duplicate rows
        df_clean = df.drop_duplicates()
        # Fill or remove missing values
        df_clean = df_clean.dropna(subset=[col for col in df.columns if df[col].isna().mean() < 0.5])
        
        logger.info(f"{len(df_clean)} records remaining after cleaning")
        return df_clean


class DataPipeline:
    """Data Processing Pipeline"""
    
    def __init__(self):
        self.steps = []
    
    def add_step(self, func, *args, **kwargs):
        """Add processing step"""
        self.steps.append((func, args, kwargs))
        return self
    
    def run(self, data: Any) -> Any:
        """Run data pipeline"""
        result = data
        for func, args, kwargs in self.steps:
            result = func(result, *args, **kwargs)
        return result


class DataGenerator:
    """Data Generator for lazy loading"""
    
    @staticmethod
    def chunk_generator(df: pd.DataFrame, chunk_size: int = 1000) -> Generator[pd.DataFrame, None, None]:
        """Generate data in chunks"""
        for i in range(0, len(df), chunk_size):
            yield df.iloc[i:i+chunk_size]
    
    @staticmethod
    def process_lazy(df: pd.DataFrame, process_func, chunk_size: int = 1000) -> Generator[pd.DataFrame, None, None]:
        """Process data lazily"""
        for chunk in DataGenerator.chunk_generator(df, chunk_size):
            yield process_func(chunk)


class DatabaseOperations:
    """Database Operations"""
    
    @staticmethod
    def save_students_to_db(db: Session, students: List[Dict[str, Any]], student_model):
        """Save student data to database"""
        try:
            for student_data in students:
                # Check if already exists
                existing = db.query(student_model).filter(student_model.student_id == student_data['student_id']).first()
                if not existing:
                    student = student_model(**student_data)
                    db.add(student)
            db.commit()
            logger.info(f"Successfully saved {len(students)} student records")
        except Exception as e:
            db.rollback()
            logger.error(f"Failed to save student data: {e}")
            raise
    
    @staticmethod
    def save_scores_to_db(db: Session, scores: List[Dict[str, Any]], score_model, student_model):
        """Save score data to database"""
        try:
            for score_data in scores:
                # Get student ID
                student = db.query(student_model).filter(student_model.student_id == score_data['student_id_str']).first()
                if student:
                    # Create score record
                    score = score_model(
                        student_id=student.id,
                        course=score_data['course'],
                        score=score_data['score'],
                        semester=score_data['semester']
                    )
                    db.add(score)
            db.commit()
            logger.info(f"Successfully saved {len(scores)} score records")
        except Exception as e:
            db.rollback()
            logger.error(f"Failed to save score data: {e}")
            raise
    
    @staticmethod
    def get_student_scores(db: Session, student_model, score_model) -> pd.DataFrame:
        """Get student score data"""
        query = db.query(
            student_model.name,
            student_model.student_id,
            score_model.course,
            score_model.score,
            score_model.semester
        ).join(score_model, student_model.id == score_model.student_id)
        
        results = query.all()
        df = pd.DataFrame(results, columns=['name', 'student_id', 'course', 'score', 'semester'])
        return df