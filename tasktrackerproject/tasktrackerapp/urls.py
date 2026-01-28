from django.urls import path
from . import views

urlpatterns = [
    path('addtask/', views.post_task),
    path('gettask/<int:task_id>/', views.get_task),
    path('updatetask/<int:task_id>/', views.update_task, name='task_update'),
    path('deletetask/<int:task_id>/', views.delete_task, name='delete_task'),
    path('json/gettask/<int:task_id>/', views.json_get_task),
    path('json/getalltasks/', views.getalltasks),
    path('json/inputtask/', views.inputtask),
    path('json/updatetask/', views.json_update_task),
    path('json/deletetask/', views.json_delete_task),
    ]
