from django.contrib import admin
from .models import *

# Register your models here.


# category
admin.site.register(Category)

# food
class FoodAdmin(admin.ModelAdmin):
    list_display = ('name','category', 'image_tag')
admin.site.register(Food,FoodAdmin)


class IngredientAdmin(admin.ModelAdmin):
    list_display = ('name','food', 'amt')

admin.site.register(Ingredient,IngredientAdmin)
