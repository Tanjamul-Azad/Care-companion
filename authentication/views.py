from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import logout
from patients.models import Patient
import re

def login_view(request):
    """Smart login view with enhanced validation"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        remember_me = request.POST.get('remember_me')
        
        print(f"Login attempt: {username}")  # Debug print
        
        # Smart username/email detection
        if '@' in username:
            try:
                user = User.objects.get(email=username)
                username = user.username
                print(f"Email found, using username: {username}")  # Debug print
            except User.DoesNotExist:
                messages.error(request, 'No account found with this email address.')
                return render(request, 'authentication/login.html')
        else:
            # Check if username exists
            if not User.objects.filter(username=username).exists():
                messages.error(request, 'Username not found. Please check your credentials.')
                return render(request, 'authentication/login.html')
        
        # Authenticate user
        user = authenticate(request, username=username, password=password)
        print(f"Authentication result: {user}")  # Debug print
        
        if user is not None:
            if user.is_active:
                login(request, user)
                
                # Set session expiry based on remember me
                if not remember_me:
                    request.session.set_expiry(0)  # Session expires when browser closes
                else:
                    request.session.set_expiry(1209600)  # 2 weeks
                
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                
                # Redirect to dashboard
                return redirect('dashboard')
            else:
                messages.error(request, 'Your account has been deactivated. Please contact support.')
        else:
            messages.error(request, 'Invalid password. Please try again.')
    
    return render(request, 'authentication/login.html')

def signup_view(request):
    """Smart signup view with comprehensive validation"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        # Get form data
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        username = request.POST.get('username', '').strip().lower()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')
        date_of_birth = request.POST.get('date_of_birth', '')
        gender = request.POST.get('gender', '')
        phone = request.POST.get('phone', '').strip()
        terms = request.POST.get('terms')
        
        print(f"Form data received: {request.POST}")  # Debug print
        
        # Validation
        errors = []
        
        # Name validation
        if not first_name or len(first_name) < 2:
            errors.append('First name must be at least 2 characters long.')
        
        if not last_name or len(last_name) < 2:
            errors.append('Last name must be at least 2 characters long.')
        
        # Email validation
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, email):
            errors.append('Please enter a valid email address.')
        elif User.objects.filter(email=email).exists():
            errors.append('An account with this email already exists.')
        
        # Username validation
        if not username or len(username) < 3:
            errors.append('Username must be at least 3 characters long.')
        elif not re.match(r'^[a-zA-Z0-9_]+$', username):
            errors.append('Username can only contain letters, numbers, and underscores.')
        elif User.objects.filter(username=username).exists():
            errors.append('This username is already taken.')
        
        # Password validation
        if len(password1) < 8:
            errors.append('Password must be at least 8 characters long.')
        elif password1 != password2:
            errors.append('Passwords do not match.')
        
        # Date of birth validation
        if not date_of_birth:
            errors.append('Please select your date of birth.')
        
        # Gender validation
        if not gender:
            errors.append('Please select your gender.')
        
        # Terms validation
        if not terms:
            errors.append('You must agree to the Terms of Service and Privacy Policy.')
        
        # Phone validation (optional)
        if phone and not re.match(r'^\+?1?\d{9,15}$', phone):
            errors.append('Please enter a valid phone number.')
        
        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'authentication/signup.html')
        
        try:
            # Create user
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=first_name,
                last_name=last_name
            )
            print(f"User created: {user.username}")  # Debug print
            
            # Create patient profile
            patient = Patient.objects.create(
                user=user,
                patient_id=f"PAT{user.id:04d}",  # Generate patient ID
                first_name=first_name,
                last_name=last_name,
                date_of_birth=date_of_birth,
                gender=gender,
                phone=phone,
                emergency_contact=f"{first_name} {last_name}",
                emergency_phone=phone or "Not provided",
                medical_conditions="",
                allergies="",
                blood_type="N/A"
            )
            print(f"Patient created: {patient.patient_id}")  # Debug print
            
            # Auto-login user
            user = authenticate(request, username=username, password=password1)
            if user:
                login(request, user)
                messages.success(request, f'Welcome to Care Companion, {first_name}! Your account has been created successfully.')
                return redirect('dashboard')
            else:
                messages.error(request, 'Account created but login failed. Please try logging in manually.')
                return redirect('login')
            
        except Exception as e:
            messages.error(request, f'An error occurred while creating your account: {str(e)}')
            print(f"Signup error: {e}")
            import traceback
            traceback.print_exc()
    
    return render(request, 'authentication/signup.html')

@login_required
def logout_view(request):
    """Logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')

@login_required
def profile_view(request):
    """User profile view"""
    try:
        patient = request.user.patient_profile
    except Patient.DoesNotExist:
        patient = None
    
    context = {
        'patient': patient,
        'user': request.user
    }
    return render(request, 'authentication/profile.html', context)

@login_required
def update_profile(request):
    """Update user profile"""
    if request.method == 'POST':
        try:
            patient = request.user.patient_profile
            
            # Update user info
            request.user.first_name = request.POST.get('first_name', request.user.first_name)
            request.user.last_name = request.POST.get('last_name', request.user.last_name)
            request.user.email = request.POST.get('email', request.user.email)
            request.user.save()
            
            # Update patient info
            patient.first_name = request.POST.get('first_name', patient.first_name)
            patient.last_name = request.POST.get('last_name', patient.last_name)
            patient.phone = request.POST.get('phone', patient.phone)
            patient.medical_conditions = request.POST.get('medical_conditions', patient.medical_conditions)
            patient.allergies = request.POST.get('allergies', patient.allergies)
            patient.blood_type = request.POST.get('blood_type', patient.blood_type)
            patient.save()
            
            messages.success(request, 'Your profile has been updated successfully.')
            
        except Exception as e:
            messages.error(request, 'An error occurred while updating your profile.')
            print(f"Profile update error: {e}")
    
    return redirect('profile')
