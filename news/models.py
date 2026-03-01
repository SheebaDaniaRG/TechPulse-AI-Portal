from django.db import models
from tools.models import Tool

class NewsArticle(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    link = models.URLField()
    tool = models.ForeignKey(Tool, on_delete=models.CASCADE)

    def __str__(self):
        return self.title