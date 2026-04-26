from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData
from sqlalchemy_serializer import SerializerMixin  

metadata = MetaData(naming_convention={
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
})

db = SQLAlchemy(metadata=metadata)


class Exercise(db.Model, SerializerMixin):
    __tablename__ = 'exercises'
    # This rule prevents infinite loops when converting to JSON
    serialize_rules = ('-workout_exercises.exercise',)

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    category = db.Column(db.String)
    equipment_needed = db.Column(db.Boolean)

    # ADD THIS:
    workout_exercises = db.relationship('WorkoutExercise', back_populates='exercise', cascade='all, delete-orphan')

class Workout(db.Model, SerializerMixin):
    __tablename__ = 'workouts'
    serialize_rules = ('-workout_exercises.workout',)

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.String) 
    duration_minutes = db.Column(db.Integer)
    notes = db.Column(db.Text)

    # ADD THIS:
    workout_exercises = db.relationship('WorkoutExercise', back_populates='workout', cascade='all, delete-orphan')

class WorkoutExercise(db.Model, SerializerMixin):
    __tablename__ = 'workout_exercises'
    serialize_rules = ('-workout.workout_exercises', '-exercise.workout_exercises')

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'))
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'))
    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    # These back_populates must match the variable names added above
    workout = db.relationship('Workout', back_populates='workout_exercises')
    exercise = db.relationship('Exercise', back_populates='workout_exercises')



