import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from app import app
from models import db, Exercise, Workout, WorkoutExercise


@pytest.fixture
def client():
    # Setup: Use an in-memory database for testing
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['TESTING'] = True
    
    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.session.remove()
        db.drop_all()

def test_get_workouts_empty(client):
    """GET /workouts should return an empty list initially."""
    response = client.get('/workouts')
    assert response.status_code == 200
    assert response.json == []

def test_post_exercise(client):
    """POST /exercises should create a new exercise."""
    data = {
        "name": "Pullups",
        "category": "Calisthenics",
        "equipment_needed": True
    }
    response = client.post('/exercises', json=data)
    assert response.status_code == 201
    assert response.json['name'] == "Pullups"

def test_post_workout(client):
    """POST /workouts should create a new workout."""
    data = {
        "date": "2024-06-01",
        "duration_minutes": 60,
        "notes": "Leg Day"
    }
    response = client.post('/workouts', json=data)
    assert response.status_code == 201
    assert response.json['notes'] == "Leg Day"

def test_get_workout_by_id_not_found(client):
    """GET /workouts/<id> should return 404 if it doesn't exist."""
    response = client.get('/workouts/999')
    assert response.status_code == 404
    assert "error" in response.json
