from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TaskForm
from .models import Task

VALID_FILTERS = {choice for choice, _ in Task.Status.choices}


def task_list(request: HttpRequest) -> HttpResponse:
    status_filter = request.GET.get("status", "all")
    tasks = Task.objects.all()
    if status_filter in VALID_FILTERS:
        tasks = tasks.filter(status=status_filter)

    form = TaskForm()
    return render(
        request,
        "tasks/task_list.html",
        {
            "tasks": tasks,
            "form": form,
            "active_filter": status_filter,
            "counts": {
                "all": Task.objects.count(),
                "todo": Task.objects.filter(status=Task.Status.TODO).count(),
                "in_progress": Task.objects.filter(status=Task.Status.IN_PROGRESS).count(),
                "completed": Task.objects.filter(status=Task.Status.COMPLETED).count(),
            },
        },
    )


@require_POST
def task_create(request: HttpRequest) -> HttpResponse:
    form = TaskForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Task created.")
        return redirect("task-list")

    tasks = Task.objects.all()
    return render(
        request,
        "tasks/task_list.html",
        {
            "tasks": tasks,
            "form": form,
            "active_filter": "all",
            "counts": {
                "all": Task.objects.count(),
                "todo": Task.objects.filter(status=Task.Status.TODO).count(),
                "in_progress": Task.objects.filter(status=Task.Status.IN_PROGRESS).count(),
                "completed": Task.objects.filter(status=Task.Status.COMPLETED).count(),
            },
        },
        status=400,
    )


@require_POST
def task_cycle_status(request: HttpRequest, task_id: int) -> HttpResponse:
    task = get_object_or_404(Task, pk=task_id)
    next_status = {
        Task.Status.TODO: Task.Status.IN_PROGRESS,
        Task.Status.IN_PROGRESS: Task.Status.COMPLETED,
        Task.Status.COMPLETED: Task.Status.TODO,
    }
    task.status = next_status[task.status]
    task.save(update_fields=["status", "updated_at"])
    messages.success(request, f"{task.title} moved to {task.get_status_display()}.")
    return redirect("task-list")


@require_POST
def task_delete(request: HttpRequest, task_id: int) -> HttpResponse:
    task = get_object_or_404(Task, pk=task_id)
    title = task.title
    task.delete()
    messages.success(request, f"{title} deleted.")
    return redirect("task-list")
