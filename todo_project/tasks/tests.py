from django.test import TestCase, Client
from django.urls import reverse
from .models import Task


class TaskModelAndViewsTest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_01_home_page_empty_state(self):
        """Test home page when there are no tasks."""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')
        self.assertContains(response, 'My To-Do List')
        self.assertContains(response, 'No tasks yet. Add your first task!')

    def test_02_add_task_get(self):
        """Test that the add task page loads properly."""
        response = self.client.get(reverse('add_task'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'add_task.html')
        self.assertContains(response, 'Add New Task')

    def test_03_add_task_post_valid(self):
        """Test creating a new task via POST."""
        response = self.client.post(reverse('add_task'), {
            'title': 'Learn Django Fundamentals',
            'description': 'Understand models, views, and templates.'
        })
        self.assertRedirects(response, reverse('home'))
        self.assertEqual(Task.objects.count(), 1)
        task = Task.objects.first()
        self.assertEqual(task.title, 'Learn Django Fundamentals')
        self.assertEqual(task.description, 'Understand models, views, and templates.')
        self.assertFalse(task.completed)

    def test_04_add_task_validation_empty_title(self):
        """Test that empty title is rejected."""
        response = self.client.post(reverse('add_task'), {
            'title': '   ',
            'description': 'Should not be created.'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Task title cannot be empty!')
        self.assertEqual(Task.objects.count(), 0)

    def test_05_add_multiple_tasks_and_view(self):
        """Test adding multiple tasks and viewing them on home page."""
        t1 = Task.objects.create(title='Task 1', description='Desc 1')
        t2 = Task.objects.create(title='Task 2', description='Desc 2')
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Task 1')
        self.assertContains(response, 'Task 2')
        self.assertEqual(response.context['total_tasks'], 2)

    def test_06_edit_task(self):
        """Test editing an existing task."""
        task = Task.objects.create(title='Old Title', description='Old Desc')
        # GET edit page
        response = self.client.get(reverse('edit_task', args=[task.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Old Title')

        # POST updated details
        response = self.client.post(reverse('edit_task', args=[task.id]), {
            'title': 'Updated Title',
            'description': 'Updated Desc'
        })
        self.assertRedirects(response, reverse('home'))
        task.refresh_from_db()
        self.assertEqual(task.title, 'Updated Title')
        self.assertEqual(task.description, 'Updated Desc')

    def test_07_toggle_complete(self):
        """Test marking a pending task as completed, and back to pending."""
        task = Task.objects.create(title='Test Task', completed=False)
        self.assertFalse(task.completed)

        # Toggle to completed
        response = self.client.get(reverse('toggle_complete', args=[task.id]))
        self.assertRedirects(response, reverse('home'))
        task.refresh_from_db()
        self.assertTrue(task.completed)

        # Toggle back to pending
        response = self.client.get(reverse('toggle_complete', args=[task.id]))
        self.assertRedirects(response, reverse('home'))
        task.refresh_from_db()
        self.assertFalse(task.completed)

    def test_08_delete_task(self):
        """Test deleting a task via POST."""
        task = Task.objects.create(title='Task to Delete')
        self.assertEqual(Task.objects.count(), 1)

        response = self.client.post(reverse('delete_task', args=[task.id]))
        self.assertRedirects(response, reverse('home'))
        self.assertEqual(Task.objects.count(), 0)

    def test_09_empty_state_after_delete(self):
        """Test that empty-state message appears after deleting all tasks."""
        task = Task.objects.create(title='Temporary Task')
        self.client.post(reverse('delete_task', args=[task.id]))
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No tasks yet. Add your first task!')
