from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskViewsTests(TestCase):
    def test_task_list_shows_open_tasks_by_default(self):
        Task.objects.create(title='Open task')
        Task.objects.create(title='Done task', is_complete=True)

        response = self.client.get(reverse('tasks:list'))

        self.assertContains(response, 'Open task')
        self.assertNotContains(response, 'Done task')

    def test_create_task(self):
        response = self.client.post(
            reverse('tasks:create'),
            {
                'title': 'Plan sprint',
                'description': 'Choose the next batch of work.',
                'priority': Task.Priority.HIGH,
                'due_date': '2026-06-10',
                'is_complete': '',
            },
        )

        self.assertRedirects(response, reverse('tasks:list'))
        self.assertTrue(Task.objects.filter(title='Plan sprint').exists())

# Create your tests here.
