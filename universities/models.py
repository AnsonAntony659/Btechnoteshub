from django.db import models

class University(models.Model):
    name = models.CharField(max_length=200)

    is_verified = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name