from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import User


class MyUserCreationForm(UserCreationForm):

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'password1', 'password2']


class MyUserChangeForm(UserChangeForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'bio', 'birth_of_date', 'profile', 'cover']