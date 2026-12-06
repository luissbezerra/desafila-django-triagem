
from django.urls import path
from . import views

urlpatterns = [
    path("", views.tela_triagem, name="tela_triagem"),
]
