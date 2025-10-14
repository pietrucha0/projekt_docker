from . import db
from sqlalchemy import func
import enum

class StatusEnum(enum.Enum):
    pending = 'pending'
    in_progress = 'in-progress'
    completed = 'completed'

class PriorityEnum(enum.Enum):
    low = 'low'
    medium = 'medium'
    high = 'high'

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(128), nullable=False, unique=True)
    role = db.Column(db.String(64), nullable=True)
    created_at = db.Column(db.DateTime(timezone=True), server_default=func.now())
    tasks = db.relationship('Task', back_populates='user', cascade='all, delete-orphan')

class Task(db.Model):
    __tablename__ = 'tasks'
    task_id = db.Column(db.Integer, primary_key=True)
    task_name = db.Column(db.String(256), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime(timezone=True), server_default=func.now())
    status = db.Column(db.Enum(StatusEnum, native_enum=False, validate_strings=True), nullable=False, server_default=StatusEnum.pending.value)
    due_date = db.Column(db.Date, nullable=True)
    priority = db.Column(db.Enum(PriorityEnum, native_enum=False, validate_strings=True), nullable=False, server_default=PriorityEnum.medium.value)

    user = db.relationship('User', back_populates='tasks')
