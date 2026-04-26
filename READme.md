Entities:

1. Exercise

id (integer, primary key)
name (string)
category (string)
equipment_needed (boolean)

2. Workout

id (integer, primary key)
date (date)
duration_minutes(integer)
notes (text)

3. WorkoutExercises (Join Table)

id (primary key)
workout_id (foreign key to Workout)
exercise_id (foreign key to Exercise)
reps (integer)
sets (integer)
duration_seconds (integer)


Relationships: 
-A WorkoutExercise belongs to a Workout
-A Workout Exercise belongs to an Exercise
-A Workout has many WorkoutExercises
-An Exercise has many WorkoutExercises
-A Workout has many Exercises through WorkoutExercises
-An Exercise has many Workouts through WorkoutExercises


Required Endpoints:
-GET /workouts (list all workouts)
-GET /workouts/<id> (stretch goal: include reps/sets/duration data from Workout Exercises, show a single workout with its associated exercises)
-POST /workouts (create a workout)
-DELETE /workouts/<id> (stretch goal: delete associated WorkoutExercises, delete a workout)
-GET /exercises (list all exercises)
-GET /exercises/<id> (show an exercise and associated workouts)
-POST /exercises (create an exercise)
-DELETE /exercises/<id> (stretch goal: delete associated WorkoutExercises, delete an exercise)
-POST workouts/<workout_id>/exercises/<exercise_id>/<workout_exercises> (add an exercise to a workout, including reps/sets/duration)


INSTALL: 
python3.11 -m pipenv install
python3.11 -m pipenv run flask db init
pip3 install pytest






