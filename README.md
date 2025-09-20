# V-School Lesson Assignment API

**HOW TO RUN MACHINE**

1.First Clone the repository
  git clone 

2.Create and activate a virtual environment
3.Install Dependencies

4.Setup MySQL database
  Create Database python_1039;

5.Run Migration
  python manage.py makemigrations
  python manage.py migrate

6.Create Superuser(admin)
  python manage.py createsuperuser
  username:rohit
  password:kbhapkar25 
        or
  username:Teacher1
  password:t1234567

7.Run the server
  python manage.py runserver
  Project runs at: http://127.0.0.1:8000/
  Login as user:http://127.0.0.1:8000/admin/
  API base URL: http://127.0.0.1:8000/assignments/



**HOW TO RUN THE CODE(TEST API)**
  Use POSTMAN to test.

1.Teacher assigns a lesson to student
  POST: http://127.0.0.1:8000/api/assignments/
        Body:
        {
         "teacher": 1,
         "student": 2,
         "lesson": 1
        }


2.View Student’s Assignments
  GET: http://127.0.0.1:8000/api/assignments/student/{student_id}/
       http://127.0.0.1:8000/api/assignments/student/2/
      


3.Mark assignment as completed
  PATCH: http://127.0.0.1:8000/api/assignments/{id}/complete/
         http://127.0.0.1:8000/api/assignments/2/complete/


4.View assignment statuses (teacher)
  GET: http://127.0.0.1:8000/api/assignments/teacher/{teacher_id}/
       http://127.0.0.1:8000/api/assignments/teacher/1/





