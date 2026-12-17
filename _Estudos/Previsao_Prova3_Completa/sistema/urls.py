from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

app_name = 'sistema'

urlpatterns = [
    path('login/', LoginView.as_view(template_name='sistema/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
