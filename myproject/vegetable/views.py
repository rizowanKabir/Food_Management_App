from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout # Import these for authentication
from django.contrib.auth.forms import UserCreationForm # This form is good for registration if you want to use it
from django.contrib.auth.forms import AuthenticationForm # For login

def recipes(request):
    # Add recipe
    if request.method == "POST":
        data = request.POST
        recipe_name = data.get("recipe_name")
        recipe_description = data.get("recipe_description")
        recipe_image = request.FILES.get("recipe_image")

        Recipe.objects.create(
            recipe_image=recipe_image,
            recipe_name=recipe_name,
            recipe_description=recipe_description,
        )
        return redirect('/recipes')

    # Search functionality
    query = request.GET.get("q")  
    if query:
        queryset = Recipe.objects.filter(recipe_name__icontains=query) | \
                   Recipe.objects.filter(recipe_description__icontains=query)
    else:
        queryset = Recipe.objects.all()

    context = {"recipes": queryset}
    return render(request, "recipes.html", context)


# Delete recipe
def delete_recipe(request, id):
    queryset = Recipe.objects.get(id=id)
    queryset.delete()
    return redirect('/recipes')

def login_page(request):
    if request.method == "POST":
        # Use Django's built-in AuthenticationForm for robustness
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Logged in as {username}.")
                return redirect('/')  # Redirect to your home page or dashboard
            else:
                messages.error(request, "Invalid username or password.")
        else:
            # Form is not valid (e.g., empty fields)
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field.replace('_', ' ').title()}: {error}")
            messages.error(request, "Please correct the errors below.")
    else:
        form = AuthenticationForm() # A blank form for GET request

    return render(request, "login.html", {'form': form})
   
def register(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        user_name = request.POST.get("user_name")
        password = request.POST.get("password")

        user = User.objects.filter(user_name = user_name)
        if user.exists():
            messages.info(request, "username already taken")
            return redirect("/register/")


        user = User.objects.create(
            first_name = first_name,
            last_name = last_name,
            user_name = user_name
        )
        user.set_password(password)
        user.save()
        messages.info(request, "Account created successfully")
        return redirect("/register/")
    
    return render(request,"register.html")

def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login_page')


