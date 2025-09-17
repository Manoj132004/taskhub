from django.db import models

class Task(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    title = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20)
    priority = models.CharField(max_length=10)
    due_date_start = models.DateTimeField()
    due_date_end = models.DateTimeField()
    user_id = models.CharField(max_length=50)

    def __str__(self):
        return self.title
