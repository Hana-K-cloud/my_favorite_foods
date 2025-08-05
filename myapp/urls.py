from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
    path('', views.home, name='home'),
    path('food_recipe', views.food_recipe, name='food_recipe')
]
