from django.shortcuts import render

# Create your views here.
def signup_view(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST['role']

    #create user
        user = User.objects.create_user(
            first_name=first_name, 
            last_name=last_name, 
            email=email,
            password=password,
            role=role,
v        )

        if role == 'student':
            user.is_student = True
        elif role == 'teacher':
            user.is_teacher = True
        elif role == 'admin':
            user.is_admin = True
        
        user.save()
        login(request,user)
        messages.success(request, 'signup successfully !')
        return redirect('index')
    return render(request, 'authentication/register.html')

def login_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        user = authenticate(request,username=email, password=password)
        if user is not None:
            login(request,user)
            messages.success(request, 'Login successfully !')

            if user.is_admin:
                return redirect("admin_dashboard")
            elif user.is_teacher:
                return redirect("teacher_dashboard")
            elif user.is_student:
                return redirect("student_dashboard")
            else:
                messages.error(request, 'Invalid user role')
                return redirect('index')
        else:
            messages.error(request, 'Invalid Credentials')
    return render(request, 'authentication/login.html')

def forgot_password_view(request):
    if request.method == 'POST':
        email = request.POST['email']
        user = User.objects.filter(email=email).first()
        
        if user:
            token = get_radom_string(32)
            reset_request = PasswordResetRequest.objects.create(user=user, email=email, token=token)
            reset_request.send_reset_email()
            messages.success(request, 'Reset link sent to your email.')

        else:
            messages.error(request, 'Email not found')
    return render(request, 'authenticate/forgot-password.html')

def reset_password_view(request,token):
    reset_request = PasswordResetRequest.objects.filter(token).first()
    
    if not reset_request or not reset_quest.is_valid():
        messages.error(request, "Valid or expired reset link")
        return redirect('index')
    
    if request.method == 'POST':
        new_password = request.POST['new_password']
        reset_request.user.set_password(new_password)
        reset_request.user.save()
        messages.success(request, 'Password reset successfully')
        
        return redirect('login')
    return render(request, 'reset_password.html', {'token: token'})

def logout_view(request):
    logout(request)
    messages.success(request, 'You have logged out, ')
    return redirect('index')

            