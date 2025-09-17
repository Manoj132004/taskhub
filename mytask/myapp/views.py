from django.shortcuts import render, redirect
from .forms import TaskForm

def create_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('create_task')  # Redirect to same page or a success page
    else:
        form = TaskForm()
    return render(request, 'myapp/create_task.html', {'form': form})
