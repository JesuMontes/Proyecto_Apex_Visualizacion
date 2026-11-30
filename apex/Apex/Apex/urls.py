"""
URL configuration for Apex project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.contrib.auth import views as auth_views
from django.urls import path
from apex_app.admin import admin_site  # <-- Aquí está la importación que faltaba
from apex_app.views import (dashboard_view, api_chart_data, api_discipline, api_save_portfolio, after_login, manager_view,
                            api_community, api_delete_portfolio)

urlpatterns = [
    path('admin/', admin_site.urls),
    path('', dashboard_view, name='dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('inicio/', after_login, name='after_login'),
    path('manager/', manager_view, name='manager'),
    path('api/chart-data/', api_chart_data, name='api_chart_data'),
    path('api/discipline/<slug:slug>/', api_discipline, name='api_discipline'),
    path('api/portfolio/', api_save_portfolio, name='api_save_portfolio'),
    path('api/portfolio/<int:pk>/delete/', api_delete_portfolio, name='api_delete_portfolio'),
    path('api/community/', api_community, name='api_community'),
]