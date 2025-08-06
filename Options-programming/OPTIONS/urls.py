"""
URL configuration for OPTIONS project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from TG_webapp import views as tg_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('tg_webapp/', include('TG_webapp.urls')),
    path('', tg_views.index, name='home'),
    path('404/', tg_views.redirect_404, name='redirect_404'),
    #path('webhook/', tg_views.telegram_webhook, name='telegram_webhook'),  # New webhook route
]
