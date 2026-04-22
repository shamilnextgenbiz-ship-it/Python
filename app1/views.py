from django.shortcuts import render

from django.http import HttpResponse

def page(request):
    return HttpResponse("<h1> HELLO </h1>")
def page1(request):
    return HttpResponse("<h2> ee ethada naayinde mowne</h2>")

