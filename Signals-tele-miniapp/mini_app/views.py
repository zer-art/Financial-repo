from django.shortcuts import render, redirect

# Create your views here.
def home(request):
    context = {
        'title':"ALGO SIGNALS"
    }
    return render(request,'home.html',context)

def statergy(request):
    return render(request,'statergy.html')

def user(request):
    context = {
        'title':"ALGO SIGNALS"
    }
    return render(request,'user.html',context)

def render_404(request):
    return render(request, '404.html')

def redirect_view(request):
    user_agent = request.META.get('HTTP_USER_AGENT', '')
    width = int(request.GET.get('width', 0))  # Convert width to integer
    if 'Mobile' not in user_agent or width > 500:
        return redirect('404')  # Redirect to the 404 page
    return render(request, 'user.html')
