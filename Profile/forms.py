from django import forms
from . models import *
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class UserRegistrationForm(UserCreationForm):
    email=forms.EmailField()
    class Meta:
        model=User
        fields=['username','first_name','last_name','email']

    def clean(self):
        cleaned_data=super().clean()
        email=cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already registered")
        
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values():
            field.help_text=None

class UpdateForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','first_name','last_name','email']

    def clean(self):
        cleaned_data=super().clean()
        username=cleaned_data.get('username')
        email=cleaned_data.get('email')

        if username:
            qs_username=User.objects.filter(username=username)
            if self.instance.pk:
                qs_username=qs_username.exclude(pk=self.instance.pk)
            if qs_username.exists():
                self.add_error('username',"username already taken")
        if email:
            qs_email=User.objects.filter(email=email)
            if self.instance.pk:
                qs_email=qs_email.exclude(pk=self.instance.pk)
            if qs_email.exists():
                self.add_error('email','Email is already registered')
        return cleaned_data
    
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values():
            field.help_text=None
class ProfileRegistrationForm(forms.ModelForm):
    class Meta:
        model=Profile
        fields=['phone','gender','avatar']

        labels={
            'phone':'Phone:',
            'gender':'Select Gender',
            'avatar':'Select Image'
        }
        widgets={
            'phone':forms.TextInput(attrs={'placeholder':'Enter Phone number'}),
            'gender':forms.RadioSelect(),
            'avatar':forms.FileInput()
        }

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['gender'].choices=[('s','Select a Gender')]+Profile.gender_choices
        for field in self.fields.values():
            field.help_text=None