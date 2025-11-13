from django.shortcuts import render, redirect
from userauths.forms import UserRegister
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.conf import settings
from userauths.models import User

#User = settings.AUTH_USER_MODEL

def register_view(request):
    
    if request.method == "POST":
        form = UserRegister(request.POST or None)
        if form.is_valid():
            new_user = form.save()
            username = form.cleaned_data.get("username")
            messages.success(request, f"Hi {username}, votre compte est créer avec success")
            new_user = authenticate(username=form.cleaned_data['email'],
                                    password=form.cleaned_data['password1']

            )

            login(request, new_user)
            return redirect("core:index")
    else :    
        form = UserRegister()

    context = {
        'form' : form,
    }

    return render(request, "userauths/sign_up.html", context)

def login_view(request):
    
    
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = User.objects.get(email=email)
            
            user = authenticate(request, email=email, password=password)

            if user is not None:
                login(request, user)  
                messages.success(request, "You are logged in")
                return redirect("core:index")
            else:
                messages.warning(request, "user n'exite pas créer un compte")
        except:
                messages.warning(request, f"User with this {email} dosn't exite")    
            

    return render(request, 'userauths/sign_in.html')

def logout_view(request):
    logout(request)
    messages.success(request, "Your are logged out")
    return redirect("userauths:sign_in")

    
        
'''if request.user.is_authenticated:
        return redirect("core:index")'''
