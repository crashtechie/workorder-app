from django.views.generic import TemplateView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView

# Create your views here.
class SignUpView(CreateView):
    template_name = "registration/signup.html"
    success_url = reverse_lazy('login')
    fields = ['username', 'email', 'password1', 'password2']
