from django.views.generic import TemplateView
from django.shortcuts import render

class IndexView(TemplateView):
    template_name = 'index.html'

class AcercaView(TemplateView): 
    template_name = 'acerca.html'