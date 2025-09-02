from django.urls import path
from . import views

urlpatterns = [
    path('login', views.user_login, name="login"),                                                                                  # Login
    path('logout', views.user_logout, name="logout"),
    
    path('<int:team>/<int:year>/<int:kw>', views.plan, name = "plan"),
]