from django.views.generic import TemplateView, ListView
from .models import Task

# Create your views here.

class TaskListView(ListView):
    model = Task
    template_name = 'task-list.html'
