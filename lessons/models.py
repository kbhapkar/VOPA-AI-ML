from django.db import models
from django.contrib.auth.models import User

class Lesson(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return self.title


class Assignment(models.Model):
    STATUS_CHOICES = (
        ("assigned", "Assigned"),
        ("completed", "Completed"),
    )
    teacher = models.ForeignKey(User, related_name="given_assignments", on_delete=models.CASCADE)
    student = models.ForeignKey(User, related_name="student_assignments", on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="assigned")
    assigned_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.lesson.title} -> {self.student.username}"
