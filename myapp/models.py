from django.db import models
from django.utils.safestring import mark_safe


# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Categories'


class Food(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    name = models.CharField(max_length=100)
    recipe = models.TextField()
    image = models.ImageField(upload_to='images/')

    def __str__(self):
        return self.name

    def image_tag(self):
        return mark_safe('<img src="%s" width="50" height="50" />' % (self.image.url))

    class Meta:
        verbose_name_plural = 'Foods'


class Ingredient(models.Model):
    food = models.ForeignKey(Food, on_delete=models.PROTECT)
    name = models.CharField(max_length=100)
    amt = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Ingredients'
