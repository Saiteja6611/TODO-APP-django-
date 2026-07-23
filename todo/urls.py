from django.urls import path
from . import views
urlpatterns = [
    path('addtask/',views.addtask,name='addtask'),
    path('Complete/<int:pk>/',views.Complete,name='Complete'),
    path('Incomplete/<int:pk>/',views.Incomplete,name='Incomplete'),
    path('edit_task/<int:pk>/',views.edit_task,name='edit_task'),
    path('delete/<int:pk>/',views.delete,name='delete'),

    
]