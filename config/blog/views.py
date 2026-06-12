from django.shortcuts import render
from django.http import HttpResponse
from django.template.defaultfilters import title


# Create your views here.

def index(request):
    title = 'Hello World !'
    content = 'My first blog !'
    return render(request, 'blog/index.html', {'title': title, 'content': content}, )

def post(request):
    return HttpResponse("<h4>It's a first post</h4")