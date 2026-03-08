from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import *


class RegisterForm(UserCreationForm):

    class Meta:
        model = BlogUserModel
        fields = ['display_name','username','email','role','password1','password2']

        widgets = {

            'display_name': forms.TextInput(attrs={'class':'form-control'}),

            'username': forms.TextInput(attrs={'class':'form-control'}),

            'email': forms.EmailInput(attrs={'class':'form-control'}),

            'role': forms.Select(attrs={'class':'form-control'}),

        }


class LoginForm(forms.Form):

    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)


class PostForm(forms.ModelForm):

    class Meta:
        model = PostModel
        fields = ['title','content','category']

        widgets = {

            'title': forms.TextInput(attrs={
                'class':'form-control',
                'placeholder':'Enter post title'
            }),

            'content': forms.Textarea(attrs={
                'class':'form-control',
                'rows':6,
                'placeholder':'Write your content here...'
            }),

            'category': forms.Select(attrs={
                'class':'form-select'
            }),
        }


class CommentForm(forms.ModelForm):

    class Meta:
        model = CommentModel
        fields = ['content']