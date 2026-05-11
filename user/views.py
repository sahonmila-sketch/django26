from django.shortcuts import render
from django.http import HttpResponse    
 
def koke(request):
    return HttpResponse("Hello, world. You're at the koke index.")      
def koke2(request):
    return HttpResponse("Hello, world. You're at the koke2 index.")
def koke3(request):
    return HttpResponse("Hello, world. You're at the koke3 index.")

# Create your views here.
