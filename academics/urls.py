from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, CourseViewSet, EnrollmentViewSet

# DefaultRouter auto-generates all CRUD URLs:
#   GET/POST   /api/students/
#   GET/PUT/PATCH/DELETE  /api/students/{id}/
#   (same pattern for courses and enrollments)
router = DefaultRouter()
router.register(r'students', StudentViewSet, basename='student')
router.register(r'courses', CourseViewSet, basename='course')
router.register(r'enrollments', EnrollmentViewSet, basename='enrollment')

urlpatterns = router.urls
