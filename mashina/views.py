from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def min_cars(request):
    return HttpResponse("Minimum darajadagi mashinalar")
def premium_cars(request):
    return HttpResponse("Primeum darajadagi mashinalar ")
