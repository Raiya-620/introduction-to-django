from django.urls import path
from .views import say_hello
# url conf module
urlpatterns = [
    path('hello/', say_hello, name='say_hello'),
]