from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import User


# ---------------- LOGIN ----------------
def login_view(request):
    print("====== LOGIN VIEW WORKING ======")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            username_lower = username.lower()

            if username_lower == "admin":
                return redirect("admin_dashboard")

            elif "staff" in username_lower:
                return redirect("staff_dashboard")

            elif "user" in username_lower:
                return redirect("user_dashboard")

            return redirect("user_dashboard")

        else:
            return render(request, "auth/login.html", {
                "error": "Invalid username or password"
            })

    return render(request, "auth/login.html")


# ---------------- REGISTER ----------------
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password")
        password2 = request.POST.get("confirm_password")

        if password1 != password2:
            return render(request, "auth/register.html", {
                "error": "Passwords do not match"
            })

        if User.objects.filter(username=username).exists():
            return render(request, "auth/register.html", {
                "error": "Username already exists"
            })

        # Create user
        User.objects.create_user(
            username=username,
            email=email,
            password=password1,
            role="user"
        )

        # ✅ Show success message
        messages.success(request, "Account created successfully!")

        # Stay on register page to show popup
        return redirect("register")

    return render(request, "auth/register.html")


# ---------------- LOGOUT ----------------
def logout_view(request):
    logout(request)
    return redirect("login")
