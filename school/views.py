from django.shortcuts import render

def home(request):
    return render(request, "home.html")

def highschool(request):
    return render(request, "highschool.html")