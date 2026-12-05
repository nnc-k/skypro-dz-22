from django.shortcuts import render
from django.http import HttpRequest, HttpResponse


def home(request: HttpRequest) -> HttpResponse:
    return render(request, "home.html")


def contacts(request: HttpRequest) -> HttpResponse:
    return render(request, "contacts.html")