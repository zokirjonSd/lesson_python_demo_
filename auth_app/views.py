from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import TemplateView


# Create your views here.

class AuthPageView(TemplateView):
    template_name = 'auth.html'

class HomePageView(TemplateView):
    template_name = 'register.html'

# def auth_page_view(request):
#     return HttpResponse("Hello, world. You're at the root of the project.")
