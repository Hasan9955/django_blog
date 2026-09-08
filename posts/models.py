from django.db import models
from categories.models import Category
from author.models import Author

# Create your models here.


class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    category = models.ManyToManyField(Category)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    def __str__(self):
        formated_title = self.title[:10] 
        if len(self.title) > 10:
            formated_title += '...'

        categories = ', '.join([category.name for category in self.category.all()])

        return f'{self.id} - {formated_title} - {self.author.name} - { categories if categories else "No Categories" }'