from flask import Flask, request, make_response, jsonify 
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from models import db, Exercise, Workout, WorkoutExercise
from datetime import datetime

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    Migrate(app, db)

    # 1. GET /workouts (List all)
    @app.route('/workouts', methods=['GET'])
    def get_workouts():
        workouts = [w.to_dict() for w in Workout.query.all()]
        return make_response(jsonify(workouts), 200)

    # 2. POST /workouts (Create)
    @app.route('/workouts', methods=['POST'])
    def post_workout():
        data = request.get_json()
        date_str = data.get('date')
        actual_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        new_workout = Workout(
            date=actual_date,
            duration_minutes=data.get('duration_minutes'),
            notes=data.get('notes')
        )
        db.session.add(new_workout)
        db.session.commit()
        return make_response(jsonify(new_workout.to_dict()), 201)

    # 3. GET /workouts/<id> (Single)
    @app.route('/workouts/<int:id>', methods=['GET'])
    def get_workout_by_id(id):
        workout = Workout.query.filter_by(id=id).first()
        if not workout:
            return make_response(jsonify({"error": "Workout not found"}), 404)
        return make_response(jsonify(workout.to_dict()), 200)

    # 4. POST /exercises (Create)
    @app.route('/exercises', methods=['POST'])
    def post_exercise():
        data = request.get_json()
        new_exercise = Exercise(
            name=data.get('name'),
            category=data.get('category'),
            equipment_needed=data.get('equipment_needed')
        )
        db.session.add(new_exercise)
        db.session.commit()
        return make_response(jsonify(new_exercise.to_dict()), 201)

    @app.route('/')
    def index():
        return {"message": "Flask App Running"}

    return app

app = create_app()

if __name__ == "__main__":
    app.run(port=5555, debug=True)
