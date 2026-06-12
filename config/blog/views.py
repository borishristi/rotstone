from django.shortcuts import render
from django.http import HttpResponse
from django.template.defaultfilters import title


# Create your views here.

def index(request):
    title = 'Hello World !'
    content = 'My first blog on this page!'
    return render(request, 'blog/index.html', {'title': title, 'content': content}, )


def post(request):
    title = ':My blog'
    content = 'List of articles!'
    return render(request, 'blog/post.html', {'title': title, 'content': content}, )
