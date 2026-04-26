from app import app
from models import db, Exercise, Workout, WorkoutExercise
from datetime import datetime

with app.app_context():
    WorkoutExercise.query.delete()
    Exercise.query.delete()
    Workout.query.delete()


    e1 = Exercise(name="Pushups", category="Calisthenics", equipment_needed=False)
    e2 = Exercise(name="Bench Press", category="Powerlifting", equipment_needed=True)
    e3 = Exercise(name="Running", category="Cardio", equipment_needed=False)
    
    db.session.add_all([e1, e2, e3])
    db.session.commit()


    w1 = Workout(
        date="2024-05-20", 
        duration_minutes=45, 
        notes="Feeling strong today!"
    )
    w2 = Workout(
        date="2024-05-21", 
        duration_minutes=30, 
        notes="Quick cardio session."
    )
    
    db.session.add_all([w1, w2])
    db.session.commit()


    we1 = WorkoutExercise(
        workout_id=w1.id, 
        exercise_id=e1.id, 
        reps=20, 
        sets=3, 
        duration_seconds=0
    )
  
    we2 = WorkoutExercise(
        workout_id=w1.id, 
        exercise_id=e2.id, 
        reps=10, 
        sets=5, 
        duration_seconds=0
    )
    
    db.session.add_all([we1, we2])
    db.session.commit()


