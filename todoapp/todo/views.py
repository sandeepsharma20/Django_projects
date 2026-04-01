from django.shortcuts import render, redirect
from .models import Task

def index(request):
    if request.method == 'POST':
        title = request.POST.get("title")
        Task.objects.create(title=title)
        return redirect("/")   # better after POST

    tasks = Task.objects.all()
    return render(request, "index.html", {"tasks": tasks})  # ✅ always return


def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect("/")   


def complete_task(request, id):
    task = Task.objects.get(id=id)
    task.completed = True
    task.save()
    return redirect("/")