from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import UserProfile
from .forms import UserProfileForm, RegisterForm, LoginForm

def register_view(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('user_list')
    return render(request, 'users/register.html', {'form': form})

def login_view(request):
    form = LoginForm(request, data=request.POST or None)
    if form.is_valid():
        login(request, form.get_user())
        return redirect('user_list')
    return render(request, 'users/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def user_list(request):
    query = request.GET.get('q', '')
    users = UserProfile.objects.filter(
        Q(first_name__icontains=query) |
        Q(last_name__icontains=query)  |
        Q(email__icontains=query)
    ).order_by('-created_at')

    paginator = Paginator(users, 5)
    page_obj  = paginator.get_page(request.GET.get('page'))

    return render(request, 'users/user_list.html', {
        'page_obj': page_obj,
        'query': query,
    })

@login_required
def user_detail(request, pk):
    user = get_object_or_404(UserProfile, pk=pk)
    return render(request, 'users/user_detail.html', {'user': user})

@login_required
def user_create(request):
    form = UserProfileForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Foydalanuvchi yaratildi!')
        return redirect('user_list')
    return render(request, 'users/user_form.html', {'form': form, 'title': 'Yangi foydalanuvchi'})

@login_required
def user_update(request, pk):
    user = get_object_or_404(UserProfile, pk=pk)
    form = UserProfileForm(request.POST or None, request.FILES or None, instance=user)
    if form.is_valid():
        form.save()
        messages.success(request, 'Yangilandi!')
        return redirect('user_list')
    return render(request, 'users/user_form.html', {'form': form, 'title': "O'zgartirish"})

@login_required
def user_delete(request, pk):
    user = get_object_or_404(UserProfile, pk=pk)
    if request.method == 'POST':
        user.delete()
        messages.success(request, "O'chirildi!")
        return redirect('user_list')
    return render(request, 'users/user_confirm_delete.html', {'user': user})
