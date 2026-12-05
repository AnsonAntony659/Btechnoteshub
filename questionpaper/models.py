
from django.db import models
from django.contrib.auth.models import User
from subjects.models import Subject


class QuestionPaper(models.Model):

    EXAM_TYPE_CHOICES = [
        ('Regular', 'Regular'),
        ('Supplementary', 'Supplementary'),
    ]

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='question_papers'
    )

    exam_year = models.IntegerField()

    exam_type = models.CharField(
        max_length=20,
        choices=EXAM_TYPE_CHOICES
    )

    file = models.FileField(upload_to='questionpapers/')

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.subject.name} - {self.exam_year} - {self.exam_type}"
