
from datetime import datetime

from werkzeug.security import generate_password_hash, check_password_hash

from .database import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    profile = db.relationship(
        "StudentProfile",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan"
    )

    roadmaps = db.relationship(
        "LearningRoadmap",
        back_populates="user",
        cascade="all, delete-orphan"
    )

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class StudentProfile(db.Model):
    __tablename__ = "student_profiles"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    # Academic background
    education_level = db.Column(db.String(100))
    study_status = db.Column(db.String(50))
    degree = db.Column(db.String(150))
    institution = db.Column(db.String(150))
    study_start_year = db.Column(db.Integer)
    graduation_year = db.Column(db.Integer)

    # Skills and career interests
    skills = db.Column(db.Text)
    interests = db.Column(db.Text)
    career_goal = db.Column(db.String(150))
    career_motivation = db.Column(db.Text)

    # Experience
    experience_level = db.Column(db.String(50))
    experience_type = db.Column(db.String(50))
    experience_details = db.Column(db.Text)

    # Learning preferences
    weekly_learning_hours = db.Column(db.Integer)
    learning_preference = db.Column(db.String(100))

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    user = db.relationship("User", back_populates="profile")


class LearningRoadmap(db.Model):
    __tablename__ = "learning_roadmaps"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    career_id = db.Column(db.String(100), nullable=False)
    career_title = db.Column(db.String(150), nullable=False)
    overview = db.Column(db.Text)

    duration = db.Column(db.String(50))
    weekly_hours = db.Column(db.String(100))

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    user = db.relationship("User", back_populates="roadmaps")

    tasks = db.relationship(
        "RoadmapTask",
        back_populates="roadmap",
        cascade="all, delete-orphan",
        order_by="RoadmapTask.id"
    )


class RoadmapTask(db.Model):
    __tablename__ = "roadmap_tasks"

    id = db.Column(db.Integer, primary_key=True)

    roadmap_id = db.Column(
        db.Integer,
        db.ForeignKey("learning_roadmaps.id"),
        nullable=False
    )

    phase_number = db.Column(db.Integer, nullable=False)
    phase_title = db.Column(db.String(200), nullable=False)
    weeks = db.Column(db.String(50))

    learning_goal = db.Column(db.Text)

    task_title = db.Column(db.String(250), nullable=False)
    task_description = db.Column(db.Text)

    project = db.Column(db.Text)

    is_completed = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    completed_at = db.Column(db.DateTime)

    roadmap = db.relationship(
        "LearningRoadmap",
        back_populates="tasks"
    )
