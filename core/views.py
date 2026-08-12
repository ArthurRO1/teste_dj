from django.shortcuts import render, HttpResponse

#Crreat your views here.

def hello(request, nome, idade):
    return HttpResponse(f"<h1>Hello, {nome} tem {idade} anos, certo ?</h1>")
