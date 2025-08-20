from django.shortcuts import render
from django.http import HttpResponse

def add(request, num1,num2):
    return HttpResponse(f'<h1>{num1+num2}</h1>')

def minus(request, num1,num2):
    return HttpResponse(f'<h1>{float(num1)-float(num2)}</h1>')

def div(request, num1,num2):
    return HttpResponse(f'<h1>{round( float(num1)/ float(num2))}</h1>')