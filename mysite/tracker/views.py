from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Food, Consume

# Home Page View
@login_required(login_url='/login/')
def index(request):
    foods = Food.objects.all()
    consumed_food = Consume.objects.filter(user=request.user)

    # Handle POST request (when user adds food)
    if request.method == "POST":
        food_name = request.POST.get('food_consumed')
        food = Food.objects.get(name=food_name)
        consume = Consume(user=request.user, food_consumed=food)
        consume.save()
        return redirect('index')  # Reload page to update table

    context = {
        'foods': foods,
        'consumed_food': consumed_food
    }
    return render(request, 'index.html', context)


# Delete consumed food
@login_required(login_url='/login/')
def delete_consume(request, id):
    consumed = Consume.objects.get(pk=id)
    if consumed.user == request.user:
        consumed.delete()
    return redirect('index')
