from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from .models import CustomUser

class SignupForm(UserCreationForm):
    name=forms.CharField(
        label="Name",
        widget=forms.TextInput(attrs={'placeholder':'Enter your name'})
    )
    password1=forms.CharField(
        label='password',
        widget=forms.PasswordInput(attrs={'placeholder':'Enter your new password'})
    )
    password2=forms.CharField(
        label='conform password',
        widget=forms.PasswordInput(attrs={'placeholder':'Enter your password again'})
    )
    profile_picture=forms.ImageField(required=False)

    role=forms.ChoiceField(
        choices=CustomUser.role_choice,
        widget=forms.Select(attrs={'class':'form-control'})
    )

    class Meta:
        model = CustomUser
        fields = ['name', 'password1', 'password2', 'profile_picture','role' ]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data['name']
        user.role = self.cleaned_data['role']
        if commit:
            user.save()
        return user    
    

class loginForm(AuthenticationForm):
    username=forms.CharField(
        label="Name",
        widget=forms.TextInput(attrs={'placeholder':'enter your name'})
    )    
    password=forms.CharField(
        label='password',
        widget=forms.PasswordInput(attrs={'placeholder':'enter your password'})
    )