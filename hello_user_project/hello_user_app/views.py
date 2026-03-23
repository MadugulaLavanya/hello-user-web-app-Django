from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def greet(request):
    name = request.GET.get('name')
    if not name:
        name = 'User'
    return render(request, 'greeting.html', {'name': name})
