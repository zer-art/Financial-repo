from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('statergy', views.statergy, name='statergy'),
    path('user', views.user, name='user'),
    path('redirect', views.redirect_view, name='redirect'),  # New redirect path
    path('404', views.render_404, name='404'),  # Add 404 path
]
