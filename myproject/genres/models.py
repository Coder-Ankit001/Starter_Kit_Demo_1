from django.db import models
from django.utils.text import slugify

from wagtail.admin.panels import FieldPanel

from wagtail.snippets.models import register_snippet


@register_snippet
class Genre(models.Model):
    title = models.CharField(max_length=20, unique=True)
    slug = models.SlugField(max_length=100, unique=True, null=True)

    panels = [
        FieldPanel("title"),
    ]

    def save(self, *args, **kwargs):
        if not self.slug and self.title:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
