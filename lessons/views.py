from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.utils.timezone import now
from .models import Assignment, Lesson
from .serializers import AssignmentSerializer


class AssignmentListCreateView(generics.ListCreateAPIView):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer


class StudentAssignmentsView(generics.ListAPIView):
    serializer_class = AssignmentSerializer

    def get_queryset(self):
        student_id = self.kwargs['student_id']
        return Assignment.objects.filter(student_id=student_id)


class AssignmentCompleteView(APIView):
    def patch(self, request, pk):
        try:
            assignment = Assignment.objects.get(pk=pk)
            assignment.status = "completed"
            assignment.completed_at = now()
            assignment.save()
            return Response(AssignmentSerializer(assignment).data, status=status.HTTP_200_OK)
        except Assignment.DoesNotExist:
            return Response({"error": "Assignment not found"}, status=status.HTTP_404_NOT_FOUND)



class TeacherAssignmentsView(generics.ListAPIView):
    serializer_class = AssignmentSerializer

    def get_queryset(self):
        teacher_id = self.kwargs['teacher_id']
        return Assignment.objects.filter(teacher_id=teacher_id)
