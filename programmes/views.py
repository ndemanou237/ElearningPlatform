from django.shortcuts import render
from .models import *
from django.views.generic import DetailView, ListView

class NiveauListView(ListView):
    context_object_name = 'niveaux'
    model = Niveau
    template_name = 'programmes/niveaulist.html'

class MatiereListView(DetailView):  
    context_object_name = 'niveaux'
    model = Niveau
    template_name = 'programmes/matierelist.html'  