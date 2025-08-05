from django.shortcuts import render


# Create your views here.
def home(request):
    return render(request, 'myapp/index.html')


def food_recipe(request):
    return render(request, 'myapp/food_recipe.html')
