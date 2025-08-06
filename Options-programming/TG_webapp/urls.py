from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('404/', views.redirect_404, name='404'),
    path('statergies/', views.statergies, name='statergies'),
    path('subscription/', views.subscription, name='subscription'),
    path('chatbot/', views.chatbot, name='chatbot'),
]
