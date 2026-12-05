from django.db import models

class Scheme(models.Model):
    department = models.ForeignKey(
        'subjects.Department',
        on_delete=models.CASCADE
    )
    name = models.CharField(max_length=100)

    is_verified = models.BooleanField(default=True)

    def __str__(self):
        return self.name