from django.shortcuts import render, redirect
from django.http import HttpResponse , JsonResponse

from .models import Project, Task

from django.shortcuts import get_object_or_404
from .forms import CreateNewTask, CreateNewProject



def hello(request):
    return render(request, 'index.html')

def about(request):
    projects = list(Project.objects.values())
    
    
    
    return render(request, 'about.html', {
        'proyectos': projects,
        })



def chau(resquest):
    return HttpResponse("<h1>Chau, World!</h1>")

def para(request, username):
    print(username)
    return HttpResponse(f"<h1>Para ti, {username}!</h1>")

def index(request):
    return render(request, 'index.html')




def projects(request):
    project = list(Project.objects.values())
    return JsonResponse(project, safe=False)





def create_task(request):
    if request.method == 'POST':
        Task.objects.create(
            title=request.POST['title'],
            descriptio=request.POST['description'],
            project=Project.objects.get(id=1)
        )
        return redirect('/tasks')
    else:
        return render(request, 'create_task.html',{
            'form': CreateNewTask()
        })


def tasks(request):
    tasks = Task.objects.all()
    return render(request, 'tasks.html', {
        'tasks': tasks
    })
    

def create_project(request):
    if request.method == 'GET':
        return render(request, 'create_project.html', {
            'form': CreateNewProject()
        })
    else:
        print(request.POST)
        Project.objects.create(
            name=request.POST['name']
        )
        return render(request, 'create_project.html', {
            'form': CreateNewProject(),
        })  
        

def project_detail(request, pk):
    project = get_object_or_404(Project,id=pk)
    a
    return render(request, 'project_detail.html', {
        'project': project
    })
