from django.shortcuts import render
from myapp import models


# Create your views here.
def home(request):
    foods=models.Food.objects.all()
    categories=models.Category.objects.all()
    return render(request, 'myapp/index.html', {'foods':foods,'categories':categories,})


def food_recipe(request,id):
    food=models.Food.objects.get(id=id)
    return render(request, 'myapp/food_recipe.html', {'food':food})
