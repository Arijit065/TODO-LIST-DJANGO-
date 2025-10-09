from django.shortcuts import render, redirect
from .models import Task

def home(request):
    if request.method == 'POST':
        new_task = request.POST['taskname']
        Task.objects.create(title=new_task)
        return redirect('home')

    tasks = Task.objects.all()
    return render(request, 'home.html', {'tasks': tasks})
