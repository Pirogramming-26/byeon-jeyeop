from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import SignupForm


def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # 가입하면 바로 로그인 처리
            return redirect('ideas:list')
    else:
        form = SignupForm()
    return render(request, 'accounts/signup.html', {'form': form})
