from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import SignupForm


def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)          # 가입하면 바로 로그인
            return redirect('ideas:list')
    else:
        form = SignupForm()
    return render(request, 'accounts/signup.html', {'form': form})


# 챌린지: 마이페이지 (내가 등록한 아이디어, 찜한 아이디어)
@login_required
def mypage(request):
    my_ideas = request.user.ideas.all().order_by('-created_at')
    starred_ideas = [star.idea for star in request.user.idea_stars.select_related('idea')]
    return render(request, 'accounts/mypage.html', {
        'my_ideas': my_ideas,
        'starred_ideas': starred_ideas,
    })
