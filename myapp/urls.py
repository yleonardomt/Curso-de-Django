

from django.urls import path
from . import views


urlpatterns = [
    path('',views.index),
    path('chau/',views.chau),
    path('para/<str:username>/',views.para),
    path('projects/',views.projects),
    path('hello/',views.hello), 
    path('proyectos/',views.about ,name='proyectos'),
    path('create_task/',views.create_task),
    path('tasks/',views.tasks),
    path('create_project/', views.create_project, name='yhon'),
    path('project/<int:pk>/', views.project_detail, name='project_detail'),
    
]
