from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from . models import Task
# Create your views here.
def addtask(request):
    if request.method=="POST":
        task=request.POST.get('task')
        if task:
            Task.objects.create(task=task)
    return redirect('home')


def Complete(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.is_completed=True
    task.save()
    return redirect('home')


def Incomplete(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.is_completed=False
    task.save()
    return redirect('home')


def edit_task(request,pk):
    task=get_object_or_404(Task,pk=pk)
    if request.method=='POST':
        new_task=request.POST.get('task')
        task.task=new_task
        task.save()
        return redirect('home')
    else:
        context={
            'task':task
        }
    return render(request,'edit_task.html',context)
   
def delete(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.delete()
    return redirect('home')
