from django.shortcuts import *
from . models import *
from . forms import *
from django.db import transaction
from django.contrib import messages
from django.contrib.auth import login , logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
# Create your views here.
@transaction.atomic
def RegisterView(request,pk=None):
    user_instance=get_object_or_404(User,id=pk) if pk else None
    profile_instance=get_object_or_404(Profile,user=user_instance) if user_instance else None
    if request.method=="POST":
        if pk:
            user_form=UpdateForm(request,instance=user_instance)
        else:
            user_form=UserRegistrationForm()
        profile_form=ProfileRegistrationForm(request.POST,request.FILES,instance=profile_instance)

        if user_form.is_valid() and profile_form.is_valid():
            user=user_form.save()
            profile=profile_form.save(commit=False)
            profile.user=user
            profile.save()
            if pk:
                messages.success(request,"Profile has been updated sucessfully")
            else:
                messages.success(request,"Account has been created")
                login(request,user)
                return redirect("Profile:dashboard")

    else:
        if pk:
            user_form=UpdateForm(instance=user_instance)
        else:
            user_form=UserRegistrationForm()
        profile_form=ProfileRegistrationForm(instance=profile_instance)
    context={
        'u_f':user_form,
        'p_f':profile_form
    }
    return render(request,"register.html",context)

def LoginView(request):
    form=AuthenticationForm(request,data=request.POST)
    if request.method=="POST":
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            messages.sucess(request,f"welcome back {user.username}")
            return redirect("Profile:dashboard")
        else:
            messages.error(request,"Invalid username and password")
    else:
        form=AuthenticationForm()
    return render(request,"login.html",{'form':form})

def LogoutView(request):
    logout(request)
    messages.success(request,"You've been sign out")
    return redirect("Profile:login")
@login_required
def DashboardView(request):
    return render(request,"dashboard.html")