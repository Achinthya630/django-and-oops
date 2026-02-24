from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def home(request):
    if request.method == "POST":
        title = request.POST.get('title')
        Task.objects.create(title=title)

    tasks = Task.objects.all()
    return render(request, 'todo/home.html', {'tasks': tasks})


def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = True
    task.save()
    return redirect('todo:home')


def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('todo:home')


def edit_task(request, task_id):
    task = get_object_or_404(Task, id = task_id)

    if request.method == "POST":
        task.title = request.POST.get('title')
        task.save()
        return redirect('todo:home')
    
    return render(request, 'todo/edit.html', {'task': task})