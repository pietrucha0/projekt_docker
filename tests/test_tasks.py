import pytest
from app import create_app, db
from app.models import User, Task

@pytest.fixture
def app():
    app = create_app()
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['TESTING'] = True
    with app.app_context():
        db.create_all()
        # testowy user
        user = User(username='testuser')
        db.session.add(user)
        db.session.commit()
    yield app
    with app.app_context():
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

def test_create_task(client):
    res = client.post('/api/tasks', json={'task_name': 'Test Task', 'user_id': 1})
    assert res.status_code == 201
    data = res.get_json()
    assert data['task_name'] == 'Test Task'

def test_list_tasks(client):
    client.post('/api/tasks', json={'task_name': 'Test Task', 'user_id': 1})
    res = client.get('/api/tasks')
    data = res.get_json()
    assert len(data) == 1

def test_update_task(client):
    client.post('/api/tasks', json={'task_name': 'Old Name', 'user_id': 1})
    res = client.put('/api/tasks/1', json={'task_name': 'New Name'})
    assert res.status_code == 200
    data = res.get_json()
    assert data['task_name'] == 'New Name'

def test_delete_task(client):
    client.post('/api/tasks', json={'task_name': 'To Delete', 'user_id': 1})
    res = client.delete('/api/tasks/1')
    assert res.status_code == 200
    res = client.get('/api/tasks/1')
    assert res.status_code == 404
