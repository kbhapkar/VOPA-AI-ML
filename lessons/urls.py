from django.urls import path
from .views import AssignmentListCreateView, StudentAssignmentsView, AssignmentCompleteView, TeacherAssignmentsView

urlpatterns = [
    path('assignments/', AssignmentListCreateView.as_view(), name='assignment-list-create'),
    path('assignments/student/<int:student_id>/', StudentAssignmentsView.as_view(), name='student-assignments'),
    path('assignments/<int:pk>/complete/', AssignmentCompleteView.as_view(), name='assignment-complete'),
    path('assignments/teacher/<int:teacher_id>/', TeacherAssignmentsView.as_view(), name='teacher-assignments'),
]
