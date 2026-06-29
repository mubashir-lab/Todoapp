from django.shortcuts import render
from Tasks.forms import TaskForm
from Tasks.models import Task
from django.shortcuts import redirect

# Create your views here.
def list_tasks(request):
    tasks = Task.objects.all().order_by('title')
    if request.method=="GET":
        search=request.GET.get('search')
        if search != None:
            tasks=Task.objects.filter(title__icontains = search)

    return render(request, 'list_tasks.html', {'tasks' : tasks})


def add_task(request):
    if request.method=='POST':
        title=request.POST.get('title')
        description=request.POST.get('description')
        if title!='' and description!='':
            en=Task(title=title,description=description,status=False)
            en.save()
            return redirect('list_tasks')
    return render(request, 'add_task.html')


def edit_task(request,id):
    try:
        task = Task.objects.get(id=id)
    except Task.DoesNotExist:
        return redirect('list_tasks')
    
    if request.method=="POST":
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.status = request.POST.get('status')
        if task.status== 'Completed':
            task.status=True
        else:
            task.status=False

        task.save()
        return redirect('list_tasks')
        
    return render(request, 'edit_task.html',{'task':task})

def delete_task(request,id):
    try:
        task = Task.objects.get(id=id)
    except Task.DoesNotExist:
        return redirect('list_tasks')
    if task:
        task.delete()
    else:
        show= "NO task"
    # task.save()
    return render(request, 'list_tasks.html')
