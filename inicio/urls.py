from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^artigo/(?P<slug>[-\w]+)/$', views.artigo, name='artigo'),
]
