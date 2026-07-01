from django.shortcuts import render
from .models import HomeContent
 
def home(request):
    content = HomeContent.objects.last()
    return render(request, 'home.html', {'content': content})
