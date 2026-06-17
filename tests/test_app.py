import os
import sys

import pytest

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), '..')
    )
)

from app import app, db, User, Task


@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()

            test_user = User(
                username='testuser',
                email='test@test.com',
                password='123'
            )

            db.session.add(test_user)
            db.session.commit()

        yield client

        with app.app_context():
            db.drop_all()


def login(client):
    return client.post('/', data={
        'email': 'test@test.com',
        'password': '123'
    }, follow_redirects=True)


def test_login_success(client):

    response = login(client)

    assert response.status_code == 200


def test_register_user(client):

    response = client.post('/register', data={
        'username': 'newuser',
        'email': 'new@test.com',
        'password': '123'
    }, follow_redirects=True)

    assert response.status_code == 200


def test_add_task(client):

    login(client)

    response = client.post('/add-task', data={
        'task': 'Belajar pytest'
    }, follow_redirects=True)

    assert response.status_code == 200

    with app.app_context():
        task = Task.query.filter_by(
            title='Belajar pytest'
        ).first()

        assert task is not None


def test_complete_task(client):

    login(client)

    with app.app_context():

        user = User.query.filter_by(
            email='test@test.com'
        ).first()

        task = Task(
            title='Task test',
            user_id=user.id
        )

        db.session.add(task)
        db.session.commit()

        task_id = task.id

    response = client.get(
        f'/complete-task/{task_id}',
        follow_redirects=True
    )

    assert response.status_code == 200

    with app.app_context():

        updated_task = Task.query.get(task_id)

        assert updated_task.status == 'Completed'


def test_api_tasks(client):

    login(client)

    response = client.get('/api/tasks')

    assert response.status_code == 200