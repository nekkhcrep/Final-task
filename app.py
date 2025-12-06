#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Smart Data Analyzer System

This is a data visualization and analysis system focused on providing intuitive data presentation and analysis capabilities.
"""

import os
import sys
import logging
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy.orm import Session
import time

# Set font settings
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial']
plt.rcParams['axes.unicode_minus'] = False

# Set visualization style
sns.set_style("whitegrid")
sns.set_palette("husl")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Add project root directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import project modules
from models.database import db_manager, Student, Score
from core.data_handler import DataLoader, DataProcessor, DataPipeline, DatabaseOperations
from core.meta_processors import FilterProcessor, TransformProcessor, ReduceProcessor


def create_sample_data():
    """Create sample data"""
    logger.info("Creating sample data")
    
    # Create student data
    students_data = [
        {"name": "John", "age": 20, "gender": "Male", "student_id": "2023001"},
        {"name": "Alice", "age": 21, "gender": "Female", "student_id": "2023002"},
        {"name": "Bob", "age": 19, "gender": "Male", "student_id": "2023003"},
        {"name": "Eve", "age": 20, "gender": "Female", "student_id": "2023004"},
        {"name": "Charlie", "age": 22, "gender": "Male", "student_id": "2023005"}
    ]
    
    # Create score data
    scores_data = [
        {"student_id_str": "2023001", "course": "Mathematics", "score": 85.5, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023001", "course": "English", "score": 78.0, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023001", "course": "Computer Science", "score": 92.0, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023002", "course": "Mathematics", "score": 90.0, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023002", "course": "English", "score": 88.5, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023002", "course": "Computer Science", "score": 95.0, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023003", "course": "Mathematics", "score": 75.0, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023003", "course": "English", "score": 82.0, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023003", "course": "Computer Science", "score": 78.5, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023004", "course": "Mathematics", "score": 88.0, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023004", "course": "English", "score": 92.0, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023004", "course": "Computer Science", "score": 86.0, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023005", "course": "Mathematics", "score": 95.0, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023005", "course": "English", "score": 85.0, "semester": "2023-2024 First Semester"},
        {"student_id_str": "2023005", "course": "Computer Science", "score": 90.0, "semester": "2023-2024 First Semester"}
    ]
    
    # Save to CSV files
    students_df = pd.DataFrame(students_data)
    scores_df = pd.DataFrame(scores_data)
    
    data_dir = os.path.join(os.path.dirname(__file__), 'data')
    os.makedirs(data_dir, exist_ok=True)
    
    students_file = os.path.join(data_dir, 'students.csv')
    scores_file = os.path.join(data_dir, 'scores.csv')
    
    students_df.to_csv(students_file, index=False, encoding='utf-8-sig')
    scores_df.to_csv(scores_file, index=False, encoding='utf-8-sig')
    
    logger.info(f"Sample data saved to: {students_file} and {scores_file}")
    
    return students_file, scores_file


def demonstrate_functional_programming():
    """Demonstrate functional programming features"""
    logger.info("Demonstrating functional programming features")
    
    # Create sample data
    scores = [78, 85, 92, 75, 88]
    
    # Using map
    doubled_scores = list(map(lambda x: x * 2, scores))
    logger.info(f"Original scores: {scores}")
    logger.info(f"Doubled scores (map): {doubled_scores}")
    
    # Using filter
    passed_scores = list(filter(lambda x: x >= 60, scores))
    excellent_scores = list(filter(lambda x: x >= 90, scores))
    logger.info(f"Passing scores (filter): {passed_scores}")
    logger.info(f"Excellent scores (filter): {excellent_scores}")
    
    # Using reduce
    from functools import reduce
    total_score = reduce(lambda x, y: x + y, scores)
    avg_score = total_score / len(scores)
    logger.info(f"Total score (reduce): {total_score}")
    logger.info(f"Average score: {avg_score:.2f}")
    
    # Using processors
    filter_processor = FilterProcessor(lambda x: x >= 80)
    transform_processor = TransformProcessor(lambda x: x + 5)
    reduce_processor = ReduceProcessor(lambda x, y: x + y, 0)
    
    filtered = filter_processor.process(scores)
    transformed = transform_processor.process(scores)
    total = reduce_processor.process(scores)
    
    logger.info(f"Filtered scores using processor (>=80): {filtered}")
    logger.info(f"Transformed scores: {transformed}")
    logger.info(f"Total score calculated using processor: {total}")
    
    # Demonstrate functional programming chaining
    pipeline = DataPipeline()
    pipeline.add_step(filter_processor.process)
    pipeline.add_step(transform_processor.process)
    pipeline.add_step(lambda x: [round(num, 2) for num in x])
    
    result = pipeline.run(scores)
    logger.info(f"Functional programming pipeline result: {result}")


def demonstrate_basic_processing():
    """Demonstrate basic data processing functionality"""
    logger.info("Demonstrating basic data processing functionality")
    
    # Create sample data
    scores = [85, 92, 78, 65, 90, 88, 75, 95]
    
    # Using map
    doubled_scores = list(map(lambda x: x * 2, scores))
    logger.info(f"Original scores: {scores}")
    logger.info(f"Doubled scores: {doubled_scores}")
    
    # Using filter
    passed_scores = list(filter(lambda x: x >= 60, scores))
    excellent_scores = list(filter(lambda x: x >= 90, scores))
    logger.info(f"Passed scores: {passed_scores}")
    logger.info(f"Excellent scores: {excellent_scores}")
    
    # Using reduce
    from functools import reduce
    total_score = reduce(lambda x, y: x + y, scores)
    avg_score = total_score / len(scores)
    logger.info(f"Total score: {total_score}")
    logger.info(f"Average score: {avg_score:.2f}")


def demonstrate_database_operations():
    """Demonstrate database operations"""
    logger.info("Demonstrating database operations")
    
    # Create database tables
    db_manager.create_tables()
    logger.info("Database tables created")
    
    # Load data
    data_dir = os.path.join(os.path.dirname(__file__), 'data')
    students_file = os.path.join(data_dir, 'students.csv')
    scores_file = os.path.join(data_dir, 'scores.csv')
    
    students_df = pd.read_csv(students_file)
    scores_df = pd.read_csv(scores_file)
    
    # Use context manager for database session
    with next(db_manager.get_db()) as db:
        # Save student data
        students_data = students_df.to_dict('records')
        DatabaseOperations.save_students_to_db(db, students_data, Student)
        
        # Save score data
        scores_data = scores_df.to_dict('records')
        DatabaseOperations.save_scores_to_db(db, scores_data, Score, Student)
        
        # Query data
        logger.info("Querying data from database")
        
        # Query all students
        students = db.query(Student).all()
        logger.info(f"Number of students in database: {len(students)}")
        for student in students[:3]:  # Show only first 3
            logger.info(f"Student: {student.name}, ID: {student.student_id}")
        
        # Query all scores
        scores = db.query(Score).all()
        logger.info(f"Number of score records in database: {len(scores)}")
        
        # Use SQLAlchemy ORM relationship query
        for student in students[:2]:
            logger.info(f"Scores for student {student.name}:")
            for score in student.scores:
                logger.info(f"  - Course: {score.course}, Score: {score.score}")
        
        # Get student score data for analysis
        student_scores_df = DatabaseOperations.get_student_scores(db, Student, Score)
        logger.info(f"Number of rows in student score data: {len(student_scores_df)}")
        
    return student_scores_df


def visualize_data(student_scores_df):
    """Visualize analysis results"""
    logger.info("Performing data visualization")
    
    if student_scores_df.empty:
        logger.warning("No data available for visualization")
        return
    
    # Create visualization directory
    viz_dir = os.path.join(os.path.dirname(__file__), 'visualizations')
    os.makedirs(viz_dir, exist_ok=True)
    
    # 1. Score distribution histogram
    plt.figure(figsize=(10, 6))
    sns.histplot(student_scores_df['score'], bins=10, kde=True)
    plt.title('Score Distribution Histogram')
    plt.xlabel('Score')
    plt.ylabel('Frequency')
    hist_file = os.path.join(viz_dir, 'score_distribution.png')
    plt.savefig(hist_file)
    plt.close()
    logger.info(f"Score distribution histogram saved to: {hist_file}")
    
    # 2. Average score by course bar chart
    plt.figure(figsize=(12, 6))
    course_avg = student_scores_df.groupby('course')['score'].mean().sort_values(ascending=False)
    sns.barplot(x=course_avg.index, y=course_avg.values)
    plt.title('Average Score by Course')
    plt.xlabel('Course')
    plt.ylabel('Average Score')
    plt.xticks(rotation=45)
    plt.tight_layout()
    course_file = os.path.join(viz_dir, 'course_avg_scores.png')
    plt.savefig(course_file)
    plt.close()
    logger.info(f"Course average scores chart saved to: {course_file}")
    
    # 3. Student scores heatmap
    pivot_data = student_scores_df.pivot_table(index='student_id', columns='course', values='score')
    plt.figure(figsize=(12, 8))
    sns.heatmap(pivot_data, annot=True, cmap='YlGnBu', fmt='.1f')
    plt.title('Student Scores Heatmap')
    plt.tight_layout()
    heatmap_file = os.path.join(viz_dir, 'student_scores_heatmap.png')
    plt.savefig(heatmap_file)
    plt.close()
    logger.info(f"Student scores heatmap saved to: {heatmap_file}")
    
    # 4. Score boxplot by course
    plt.figure(figsize=(12, 6))
    sns.boxplot(x='course', y='score', data=student_scores_df)
    plt.title('Score Distribution by Course')
    plt.xlabel('Course')
    plt.ylabel('Score')
    plt.xticks(rotation=45)
    plt.tight_layout()
    boxplot_file = os.path.join(viz_dir, 'score_boxplot.png')
    plt.savefig(boxplot_file)
    plt.close()
    logger.info(f"Score boxplot saved to: {boxplot_file}")
    
    # 5. Student average score ranking
    plt.figure(figsize=(12, 6))
    student_avg = student_scores_df.groupby('student_id')['score'].mean().sort_values(ascending=False)
    sns.barplot(x=student_avg.index, y=student_avg.values)
    plt.title('Student Average Score Ranking')
    plt.xlabel('Student ID')
    plt.ylabel('Average Score')
    plt.tight_layout()
    student_rank_file = os.path.join(viz_dir, 'student_avg_rank.png')
    plt.savefig(student_rank_file)
    plt.close()
    logger.info(f"Student ranking chart saved to: {student_rank_file}")


def perform_data_analysis(student_scores_df):
    """Perform data analysis"""
    logger.info("Performing data analysis")
    
    if student_scores_df.empty:
        logger.warning("No data available for analysis")
        return
    
    # Basic statistics
    overall_stats = student_scores_df['score'].describe()
    logger.info("\nScore Statistics Summary:")
    logger.info(f"{overall_stats}")
    
    # Group statistics by student
    student_stats = student_scores_df.groupby('student_id').agg({
        'score': ['mean', 'std', 'min', 'max', 'count']
    }).reset_index()
    student_stats.columns = ['student_id', 'avg_score', 'std_dev', 'min_score', 'max_score', 'course_count']
    
    logger.info("\nStudent Score Statistics:")
    for _, row in student_stats.iterrows():
        logger.info(
            f"Student {row['student_id']}: "
            f"Average {row['avg_score']:.2f}, "
            f"Std Dev {row['std_dev']:.2f}, "
            f"Max {row['max_score']:.2f}, "
            f"Min {row['min_score']:.2f}, "
            f"Courses {int(row['course_count'])}"
        )
    
    # Group statistics by course
    course_stats = student_scores_df.groupby('course').agg({
        'score': ['mean', 'count']
    }).reset_index()
    course_stats.columns = ['course', 'avg_score', 'student_count']
    
    logger.info("\nCourse Score Statistics:")
    for _, row in course_stats.iterrows():
        logger.info(
            f"Course {row['course']}: "
            f"Average {row['avg_score']:.2f}, "
            f"Students {int(row['student_count'])}"
        )
    
    # Analyze excellent students
    logger.info("\nExcellent Students Analysis:")
    for course in student_scores_df['course'].unique():
        course_data = student_scores_df[student_scores_df['course'] == course]
        excellent_students = course_data[course_data['score'] >= 90]
        logger.info(f"Course {course} excellent students({len(excellent_students)}): {list(excellent_students['student_id'])}")
    
    # Perform data visualization
    visualize_data(student_scores_df)


def main():
    """Main function"""
    logger.info("Starting Smart Data Analyzer Visualization System")
    
    try:
        # 1. Create sample data
        create_sample_data()
        
        # 2. Demonstrate basic data processing
        demonstrate_basic_processing()
        
        # 3. Demonstrate database operations
        student_scores_df = demonstrate_database_operations()
        
        # 4. Perform data analysis and visualization
        perform_data_analysis(student_scores_df)
        
        logger.info("Smart Data Analyzer Visualization System demonstration completed!")
        logger.info("\nGenerated visualization charts are saved in: visualizations/ directory")
        logger.info("You can directly open these chart files to view the analysis results")
        
    except Exception as e:
        logger.error(f"System running error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == '__main__':
    main()