from django.db import models
from django_mysql.models import ListCharField, ListTextField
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
    description = models.TextField(default='')
    ingredients = ListTextField(
        base_field=models.CharField(max_length=100),
        max_length=(20 * 100),
        default='',
    )
    recipe = models.TextField()
    image = models.ImageField(upload_to='images/',null=True, blank=True)

    def __str__(self):
        return self.name

    def image_tag(self):
        return mark_safe('<img src="%s" width="50" height="50" />' % (self.image.url))

    class Meta:
        verbose_name_plural = 'Foods'
