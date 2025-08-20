from django.shortcuts import render,redirect
from .models import User
from django.contrib import messages
from .forms import SignupForm, LoginForm


def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            password_confirm = form.cleaned_data['password_confirm']

            # Check if password and confirmation match
            if password != password_confirm:
                messages.error(request, "Passwords do not match!")
                return redirect('signup')

            # Check if username already exists
            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already taken!")
                return redirect('signup')

            # Check if email already exists
            if User.objects.filter(email=email).exists():
                messages.error(request, "Email already in use!")
                return redirect('signup')

            # Create the new user
            user = User.objects.create(username=username, email=email, password=password)
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('login')
    else:
        form = SignupForm()
    return render(request, 'signup.html', {'form': form})



def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            
            # Check credentials manually
            try:
                user = User.objects.get(username=username   )
                if user.password == password:
                    request.session['user_id'] = user.id  # Storing user ID in session
                    messages.success(request, "Logged in successfully!")
                    return redirect('home')  # Redirect to home or any other page
                else:
                    messages.error(request, "Incorrect password!")
            except User.DoesNotExist:
                messages.error(request, "User does not exist!")

    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})


def index(request):
    return render(request, 'index.html')



def home(request):
    return render(request, 'home.html')


def logout_view(request):
    try:
        del request.session['user_id']
    except KeyError:
        pass  # If the user is not logged in, it does nothing
    return render(request, 'index.html')


def profile(request):
    user = User.objects.get(id=request.session.get('user_id'))
    return render(request, 'profile.html', {'user': user})  # Pass 'user' to the template

def search(request):
    return render(request, 'search.html') 
