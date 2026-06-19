from django.db import models

status_choices = [
    ('False', 'False'),
    ('True', 'True'),

]
class Task(models.Model):
    title = models.CharField(max_length=150)
    completed = models.CharField(max_length=50, default='False', choices=status_choices)
    def __str__(self):
        return self.title
