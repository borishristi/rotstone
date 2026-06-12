from django.shortcuts import render
from django.http import HttpResponse
from django.template.defaultfilters import title


# Create your views here.

def index(request):
    title = 'Hello World !'
    content = 'My first blog on this page!'
    return render(request, 'blog/index.html', {'title': title, 'content': content}, )


def about(request):
    return render(request, 'blog/about.html', {'title': 'About'})


def contact(request):
    return render(request, 'blog/contact.html', {'title': 'Contact'})


def services(request):
    return render(request, 'blog/services.html', {'title': 'services'})


def portfolio(request):
    return render(request, 'blog/portfolio.html', {'title': 'portfolio'})


def post(request):
    title = ':My blog'
    content = 'List of articles!'
    return render(request, 'blog/post.html', {'title': title, 'content': content}, )


def post_details(request, slug):
    title = 'My slug'
    content = 'post details!'
    return render(request, 'blog/post-details.html', {'title': title, 'content': content}, )
