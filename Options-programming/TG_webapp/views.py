from django.shortcuts import render

def index(request):
    return render(request, 'home.html')

def redirect_404(request):
    return render(request, '404.html')

def statergies(request):
    return render(request, 'statergies.html')

def subscription(request):
    return render(request, 'subscription.html')

def chatbot(request):
    return render(request, 'chatbot.html')
