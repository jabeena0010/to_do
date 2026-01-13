from django.db import models

# Create your models here.

class TaskApiModel(models.Model):

    priority_choices = [('High','High'),
                        ('Low','Low')]
    
    priority = models.CharField(max_length=50,choices=priority_choices)

    task_name = models.CharField(max_length=100)

    created_date=models.DateTimeField(auto_now_add=True)

    is_completed = models.BooleanField(default=False)
