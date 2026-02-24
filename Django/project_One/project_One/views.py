from django.http import HttpResponse
from django.shortcuts import render

def home(request):
  # return HttpResponse("Hello world")
  return render(request, "website/index.html")

def about(request):
  # return HttpResponse("This is the about page??")
  return render(request,"website/about.html") # i should be using double quotes here mandatorily for some reason

def contactMe(request):
  # return HttpResponse("Hello world")
  return render(request,"website/contact.html")