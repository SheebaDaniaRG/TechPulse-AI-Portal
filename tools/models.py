from django.db import models

class Tool(models.Model):
    name = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    is_trending = models.BooleanField(default=False)

    def __str__(self):
        return self.name
