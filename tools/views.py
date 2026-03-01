from django.views.generic import ListView, DetailView
from .models import Tool

class ToolListView(ListView):
    model = Tool
    template_name = 'tools/tool_list.html'

class ToolDetailView(DetailView):
    model = Tool
    template_name = 'tools/tool_detail.html'