from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('about', views.about, name='about'),
    path('services', views.services, name='services'),
    path('portfolio', views.portfolio, name='portfolio'),
    path('post', views.post, name='post'),
    path('post/<slug>', views.post_details, name='post_details'),
    path('contact', views.contact, name='contact'),
]
