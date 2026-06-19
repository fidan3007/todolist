from django.shortcuts import render,redirect 
from core.models import *

def index(request):
    tasks = Task.objects.all()
   
    completed_count = Task.objects.filter(completed = 'True').count()
    context = {
        'tasks':tasks,
        
        'completed_count':completed_count,
    }
    return render(request, 'list.html',context)

def add(request):
    if request.method == 'POST':
        title = request.POST.get('title')

        task = Task()
        task.title = title 
        task.save()
        return redirect('/')
    return render(request, 'add.html')

def complete(request, id):
    task = Task.objects.get(id=id)
    if task.completed == 'True':
        task.completed = False
    else:
        task.completed = True
    task.save()
    return redirect('/')

def delete(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('/')