from django.db import models
from wagtail.snippets.models import register_snippet

class Character(models.Model):
    name = models.CharField(max_length=50)
    votes = models.IntegerField(default=0)
    gender = models.CharField(
        max_length=10,
        choices=[
            ("male", "Male"),
            ("female", "Female"),
            ("none", "None"),
        ],
    )

    skills = models.CharField(max_length=100)

    def __str__(self):
        return self.name
