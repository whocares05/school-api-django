from django.core.management.base import BaseCommand
from academics.models import Student, Course, Enrollment

STUDENTS = [
    {"name": "Ali Khan",    "email": "ali@example.com",    "age": 21},
    {"name": "Sara Ahmed",  "email": "sara@example.com",   "age": 22},
    {"name": "Hamza Malik", "email": "hamza@example.com",  "age": 20},
    {"name": "Ayesha Noor", "email": "ayesha@example.com", "age": 23},
    {"name": "Usman Tariq", "email": "usman@example.com",  "age": 24},
]

COURSES = [
    {"title": "Python Basics",          "code": "PY101",   "description": "Introduction to Python programming"},
    {"title": "Django REST Framework",  "code": "DRF201",  "description": "Building REST APIs using Django REST Framework"},
    {"title": "Database Design",        "code": "DB301",   "description": "Relational database design and normalization"},
    {"title": "Web Development",        "code": "WEB102",  "description": "HTML, CSS, JavaScript, and backend integration"},
    {"title": "API Security",           "code": "SEC401",  "description": "Authentication, authorization, and secure API practices"},
]

ENROLLMENTS = [
    {"student_email": "ali@example.com",    "course_code": "PY101",  "status": "active"},
    {"student_email": "sara@example.com",   "course_code": "DRF201", "status": "active"},
    {"student_email": "hamza@example.com",  "course_code": "DB301",  "status": "completed"},
    {"student_email": "ayesha@example.com", "course_code": "WEB102", "status": "active"},
    {"student_email": "usman@example.com",  "course_code": "SEC401", "status": "dropped"},
]


class Command(BaseCommand):
    help = "Seed the database with sample students, courses, and enrollments."

    def handle(self, *args, **options):
        self.stdout.write("Seeding students...")
        for data in STUDENTS:
            # get_or_create avoids duplicates on repeated runs
            obj, created = Student.objects.get_or_create(
                email=data['email'],
                defaults={"name": data['name'], "age": data['age']}
            )
            status = "Created" if created else "Already exists"
            self.stdout.write(f"  {status}: {obj}")

        self.stdout.write("Seeding courses...")
        for data in COURSES:
            obj, created = Course.objects.get_or_create(
                code=data['code'],
                defaults={"title": data['title'], "description": data['description']}
            )
            status = "Created" if created else "Already exists"
            self.stdout.write(f"  {status}: {obj}")

        self.stdout.write("Seeding enrollments...")
        for data in ENROLLMENTS:
            try:
                student = Student.objects.get(email=data['student_email'])
                course = Course.objects.get(code=data['course_code'])
                obj, created = Enrollment.objects.get_or_create(
                    student=student,
                    course=course,
                    defaults={"status": data['status']}
                )
                status = "Created" if created else "Already exists"
                self.stdout.write(f"  {status}: {obj}")
            except (Student.DoesNotExist, Course.DoesNotExist) as e:
                self.stderr.write(f"  Skipping enrollment — {e}")

        self.stdout.write(self.style.SUCCESS("✅ Seed data loaded successfully!"))
