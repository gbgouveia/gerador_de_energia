from django.shortcuts import render
from django.http import JsonResponse

from .serial_reader import ler_dados


def dashboard(request):
    return render(request, 'dashboard.html')


def dados(request):

    data = ler_dados()

    return JsonResponse(data)