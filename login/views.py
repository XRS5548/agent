from django.shortcuts import render, redirect
from .models import UserProfile

def signup(request):
    if request.method == 'POST':
        name = request.POST.get('name') 
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        phone = request.POST.get('mobile')
        email = request.POST.get('email')
        address = request.POST.get('address')
        password = request.POST.get('password')
        role = request.POST.get('role')
        photo = request.FILES.get('photo')

        UserProfile.objects.create(
            name=name,
            email=email,
            password=password,
            address=address,
            gender=gender,
            age=age,
            phone=phone,
            role=role,
            photo=photo
        )

        return redirect('login')

    return render(request, 'signup.html')


def login_view(request):
    error = ""

    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        # Check user exists
        try:
            user = UserProfile.objects.get(email=email, password=password)
            # Login success
            request.session["user_id"] = user.id
            request.session["user_role"] = user.role
            return redirect("dashboard")
        except UserProfile.DoesNotExist:
            error = "Invalid Email or Password"

    return render(request, "login.html", {"error": error})



def dashboard(request):
    if "user_id" not in request.session:
        return redirect("login")

    user = UserProfile.objects.get(id=request.session["user_id"])

    return render(request, "dashboard.html", {"user": user})


def logout_view(request):
    request.session.flush()
    return redirect("login")