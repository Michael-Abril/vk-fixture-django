from django.http import HttpResponse
from django.urls import path


def root(_request):
    return HttpResponse("Varity Django fixture OK")


urlpatterns = [path("", root)]
