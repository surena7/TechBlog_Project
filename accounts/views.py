from django.shortcuts import render,redirect
from django.contrib import messages
from .forms import Registr_user





def signup(requste):
    if requste.method == "POST":
        form=Registr_user(requste.POST)
        if form.is_valid():
            form.save()
            username=form.cleaned_data.get("username")
            messages.success(requste,f" حساب کاربری شما با موفقیت ایجاد شد{username}")
            return redirect("login")
    else:
        form=Registr_user()
    return render(requste,"registration/signup.html",{"form":form})
        
        
        
        
