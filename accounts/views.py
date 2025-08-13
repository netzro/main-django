from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .forms import CustomUserCreationForm, CustomAuthenticationForm

class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'accounts/signup.html'

class LoginView(auth_views.LoginView):
    form_class = CustomAuthenticationForm
    template_name = 'accounts/login.html'

class LogoutView(auth_views.LogoutView):
    next_page = 'home'