from django.db import models


# Create your models here.
class Task(models.Model):
    title=models.CharField(max_length=50,null=False ,blank=False)
    description=models.TextField(max_length=200,null=False, blank=False)
    status=models.BooleanField(default=False)

    def __str__(self):
        return self.title
    
