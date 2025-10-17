from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def calculator(request):
    x = 1
    y = 2
    return x


def say_hello(request):
    # return HttpResponse("Hello, welcome to the playground app!")
    x = calculator(request)
   
    return render(request, 'hello.html', {'name': 'Django Enthusiast'})
