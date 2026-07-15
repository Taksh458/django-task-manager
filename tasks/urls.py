from django.urls import path
from . import views

urlpatterns = [
    path("", views.task_list, name="task-list"),
    path("tasks/create/", views.task_create, name="task-create"),
    path("tasks/<int:task_id>/status/", views.task_cycle_status, name="task-status"),
    path("tasks/<int:task_id>/delete/", views.task_delete, name="task-delete"),
]
