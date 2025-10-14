from flask import Blueprint, request, jsonify
from .services import TaskService
from .schemas import task_schema, tasks_schema

bp = Blueprint('tasks', __name__)

@bp.route('/tasks', methods=['POST'])
def create_task():
    errors = task_schema.validate(payload)
    if errors:
        return jsonify(errors), 400
    task = TaskService.create_task(payload)
    return task_schema.jsonify(task), 201

@bp.route('/tasks', methods=['GET'])
def list_tasks():
    tasks = TaskService.get_all_tasks()
    return tasks_schema.jsonify(tasks), 200

@bp.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = TaskService.get_task(task_id)
    return task_schema.jsonify(task), 200

@bp.route('/tasks/<int:task_id>', methods=['PUT', 'PATCH'])
def update_task(task_id):
    payload = request.get_json() or {}
    errors = task_schema.validate(payload, partial=True)
    if errors:
        return jsonify(errors), 400
    task = TaskService.update_task(task_id, payload)
    return task_schema.jsonify(task), 200

@bp.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    TaskService.delete_task(task_id)
    return jsonify({'message': 'deleted'}), 200
