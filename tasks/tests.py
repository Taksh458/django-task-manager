from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskWorkflowTests(TestCase):
    def setUp(self) -> None:
        self.task = Task.objects.create(title="Write API tests", priority=1)

    def test_01_dashboard_loads(self):
        response = self.client.get(reverse("task-list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Task workflow dashboard")

    def test_02_existing_task_is_displayed(self):
        response = self.client.get(reverse("task-list"))
        self.assertContains(response, self.task.title)

    def test_03_create_task(self):
        response = self.client.post(
            reverse("task-create"),
            {"title": "Review pull request", "description": "Check edge cases", "priority": 2},
        )
        self.assertRedirects(response, reverse("task-list"))
        self.assertTrue(Task.objects.filter(title="Review pull request").exists())

    def test_04_empty_title_is_rejected(self):
        response = self.client.post(
            reverse("task-create"),
            {"title": "   ", "description": "", "priority": 2},
        )
        self.assertEqual(response.status_code, 400)
        self.assertContains(response, "Enter a task title", status_code=400)

    def test_05_invalid_priority_is_rejected(self):
        response = self.client.post(
            reverse("task-create"),
            {"title": "Invalid priority", "description": "", "priority": 9},
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Task.objects.count(), 1)

    def test_06_status_cycles_from_todo_to_in_progress(self):
        self.client.post(reverse("task-status", args=[self.task.pk]))
        self.task.refresh_from_db()
        self.assertEqual(self.task.status, Task.Status.IN_PROGRESS)

    def test_07_status_cycles_to_completed(self):
        self.task.status = Task.Status.IN_PROGRESS
        self.task.save()
        self.client.post(reverse("task-status", args=[self.task.pk]))
        self.task.refresh_from_db()
        self.assertEqual(self.task.status, Task.Status.COMPLETED)

    def test_08_completed_filter_only_returns_completed_tasks(self):
        completed = Task.objects.create(title="Completed item", status=Task.Status.COMPLETED)
        response = self.client.get(reverse("task-list"), {"status": "completed"})
        self.assertContains(response, completed.title)
        self.assertNotContains(response, self.task.title)

    def test_09_invalid_filter_falls_back_without_error(self):
        response = self.client.get(reverse("task-list"), {"status": "unknown"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.task.title)

    def test_10_delete_task(self):
        response = self.client.post(reverse("task-delete", args=[self.task.pk]))
        self.assertRedirects(response, reverse("task-list"))
        self.assertFalse(Task.objects.filter(pk=self.task.pk).exists())

    def test_11_invalid_status_id_returns_404(self):
        response = self.client.post(reverse("task-status", args=[99999]))
        self.assertEqual(response.status_code, 404)

    def test_12_tasks_are_ordered_by_status_priority_and_date(self):
        high_priority = Task.objects.create(title="High priority", priority=1)
        low_priority = Task.objects.create(title="Low priority", priority=3)
        ordered = list(Task.objects.filter(status=Task.Status.TODO))
        self.assertLess(ordered.index(high_priority), ordered.index(low_priority))
