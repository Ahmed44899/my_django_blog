from django.shortcuts import render, redirect
from .forms import RegistrationForm, UserUpdateForm, ProfileUpdateForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib import messages
# from blog.models import Post
from django.contrib.auth.decorators import login_required
from .models import Profile

# Create your views here.

# def Login(request):
#     context = {
#         'login_form': LoginForm
#     }
#     if request.method =='POST':
#         login = LoginForm(request.POST)
#         if login.is_valid():
#             login.save()
#     return render(request, 'users/login.html', context)

def Register(request):
    context = {
        'registration_form': RegistrationForm
    }
    if request.method == 'POST':
        registration = RegistrationForm(request.POST)
     #btrg3 form fdya lw l method msh post
        if registration.is_valid():   #is valid de function gwa class UserCreation btt2kd en l data kolha l mtloba et3mlt
            username = registration.cleaned_data.get('username') # 3mlto 3shan aktbo fl success message
            registration.save()
            messages.success(request, f'Account Created for {username}!')#flash messages
            return redirect('/users/login')#bktb fl redirect ('app_name:views name')
            #cleaned data remove extra spaces and convert numbers to int type
    else:
        registration = RegistrationForm()
    
    return render(request, 'users/register.html', context)

@login_required
def Profile(request):
    # context = {'author': Post.objects.get( author = username ) }
    # posts = User.objects.get(username = username).posts.all()
    # context = {'user': User.objects.filter(username = 'ahmed').first(), 'posts': posts}
    if request.method =='POST':
        user_update_form = UserUpdateForm(request.POST, instance = request.user) #instance de hya l 
        #current instance of class to be edited, lw nsetha hy3ml new user
        profile_update_form = ProfileUpdateForm(request.POST, request.FILES,
                                                 instance = request.user.profile)
        if user_update_form.is_valid() and profile_update_form.is_valid():
            user_update_form.save()
            profile_update_form.save()
            messages.success(request, f'Account updated!')#flash messages
            return redirect('users:profile')
    else:
        user_update_form = UserUpdateForm(instance = request.user)
        profile_update_form = ProfileUpdateForm(instance = request.user.profile)

    context = {
        'user_update_form': user_update_form,
        'profile_update_form':  profile_update_form,
        'posts': request.user.posts.all(),
    }
    return render(request, 'users/profile.html', context)

