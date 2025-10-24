from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def artigo(request, slug):
    return HttpResponse(f"Exibindo o artigo com slug: {slug}")

