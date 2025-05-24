

# Create your models here.
from django.db import models

class PageContent(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    image = models.ImageField(upload_to='uploads/', null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
