from django.shortcuts import render
from django.http  import JsonResponse
from .models import Testtable

# Create your views here.
def get_users(request):
    names = Testtable.objects.all()
    for name in names:
        print(name)
