from django.db import models
from django.urls import reverse


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title


    def get_absolute_url(self):
        return reverse('book-detail',  kwargs={'pk': self.pk})
    

    