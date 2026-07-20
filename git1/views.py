from django.shortcuts import render, HttpResponse
from datetime import datetime


def index(request):
    context = {
        "title": "หน้าแรก",
        "date": datetime.now()
    }
    return render(request, "index.html", context)


def about(request):
    return render(request, "about.html")


def contact(request):
    return render(request, "contact.html")

