from django.db import models
from django.utils import timezone

class Task(models.Model):

    STATUS_CHOICES = [('todo', 'To Do'), ('in_progress', 'In Progress'), ('done', 'Done')]

    title = models.CharField(max_length=70)
    description = models.CharField(max_length=70)
    status = models.CharField(choices=STATUS_CHOICES, max_length=70)
    created_at = models.DateField(default=timezone.now)
    updated_at = models.DateField(default=timezone.now)
