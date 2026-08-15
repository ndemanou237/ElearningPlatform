from django.shortcuts import render

def acceuil(request):
    return render(request, 'utilisateurs/index.html')
