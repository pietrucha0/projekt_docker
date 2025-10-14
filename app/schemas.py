from . import ma
from marshmallow import fields, validate
from .models import StatusEnum, PriorityEnum

class UserSchema(ma.Schema):
    id = fields.Int(dump_only=True)
    username = fields.Str(required=True)
    role = fields.Str()
    created_at = fields.DateTime(dump_only=True)

class TaskSchema(ma.Schema):
    task_id = fields.Int(dump_only=True)
    task_name = fields.Str(required=True)
    user_id = fields.Int(required=True)
    created_at = fields.DateTime(dump_only=True)
    
    status = fields.Str(
        validate=validate.OneOf([s.value for s in StatusEnum]),
        load_default=StatusEnum.pending.value,
        dump_default=StatusEnum.pending.value
    )
    
    due_date = fields.Date()
    
    priority = fields.Str(
        validate=validate.OneOf([p.value for p in PriorityEnum]),
        load_default=PriorityEnum.medium.value,
        dump_default=PriorityEnum.medium.value
    )

user_schema = UserSchema()
users_schema = UserSchema(many=True)
task_schema = TaskSchema()
tasks_schema = TaskSchema(many=True)
