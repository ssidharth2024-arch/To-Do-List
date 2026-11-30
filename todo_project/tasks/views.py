from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Task


def home(request):
    """
    Display all tasks on the home page.
    Also computes counts for total, completed, and pending tasks.
    """
    tasks = Task.objects.all()
    total_tasks = tasks.count()
    completed_tasks = tasks.filter(completed=True).count()
    pending_tasks = tasks.filter(completed=False).count()

    context = {
        'tasks': tasks,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
    }
    return render(request, 'home.html', context)


def add_task(request):
    """
    Handle adding a new task.
    GET: Render the add task form.
    POST: Validate title, save new task to database, and redirect to home.
    """
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()

        # Validation: Title cannot be empty
        if not title:
            messages.error(request, 'Task title cannot be empty!')
            return render(request, 'add_task.html', {'title': title, 'description': description})

        # Save to database
        Task.objects.create(title=title, description=description)
        messages.success(request, 'Task added successfully!')
        return redirect('home')

    return render(request, 'add_task.html')


def edit_task(request, task_id):
    """
    Handle editing an existing task.
    GET: Render form pre-populated with task details.
    POST: Update task and redirect to home.
    """
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()

        # Validation: Title cannot be empty
        if not title:
            messages.error(request, 'Task title cannot be empty!')
            return render(request, 'edit_task.html', {'task': task})

        task.title = title
        task.description = description
        task.save()
        messages.success(request, 'Task updated successfully!')
        return redirect('home')

    return render(request, 'edit_task.html', {'task': task})


def toggle_complete(request, task_id):
    """
    Toggle task status between completed and pending.
    """
    task = get_object_or_404(Task, id=task_id)
    task.completed = not task.completed
    task.save()

    status_str = "completed" if task.completed else "pending"
    messages.info(request, f'Task "{task.title}" marked as {status_str}!')
    return redirect('home')


def delete_task(request, task_id):
    """
    Delete a task from the database.
    POST request is used as required for safety.
    """
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        task_title = task.title
        task.delete()
        messages.warning(request, f'Task "{task_title}" was deleted.')
    return redirect('home')
