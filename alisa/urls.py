from django.urls import path
from . import views

urlpatterns = [
    path('chat/', views.alisa_chat, name='alisa_chat'),
]
