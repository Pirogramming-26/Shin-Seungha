from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST

from .forms import IdeaForm, DevToolForm
from .models import Idea, DevTool, IdeaStar

# 기능 2: 정렬 기준 (화면에서 보낸 값 → order_by)
SORT_OPTIONS = {
    'new': ('-created_at',),               # 최신순
    'old': ('created_at',),                # 등록순
    'name': ('title',),                    # 이름순
    'star': ('-star_count', '-created_at'),  # 찜하기순
    'interest': ('-interest', '-created_at'),  # 관심도순 (추가 기준)
}


def starred_idea_ids(user):
    """로그인한 사용자가 찜한 아이디어 id 집합 (비로그인이면 빈 집합)"""
    if not user.is_authenticated:
        return set()
    return set(IdeaStar.objects.filter(user=user).values_list('idea_id', flat=True))


# ===== 아이디어 =====

def idea_list(request):
    sort = request.GET.get('sort', 'new')
    q = request.GET.get('q', '').strip()
    if sort not in SORT_OPTIONS:
        sort = 'new'

    # 찜 개수는 모델에 없어서 annotate + Count로 계산해서 정렬
    ideas = Idea.objects.select_related('devtool').annotate(star_count=Count('stars'))

    # 챌린지: 제목 또는 개발툴 이름으로 검색
    if q:
        ideas = ideas.filter(Q(title__icontains=q) | Q(devtool__name__icontains=q))

    ideas = ideas.order_by(*SORT_OPTIONS[sort])

    # 챌린지: 4개씩 페이지네이션 (정렬, 검색 값은 템플릿의 링크에 같이 붙여서 유지)
    page_obj = Paginator(ideas, 4).get_page(request.GET.get('page'))

    return render(request, 'ideas/idea_list.html', {
        'page_obj': page_obj,
        'sort': sort,
        'q': q,
        'starred_ids': starred_idea_ids(request.user),
    })


def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    return render(request, 'ideas/idea_detail.html', {
        'idea': idea,
        'is_starred': idea.pk in starred_idea_ids(request.user),
    })


@login_required
def idea_create(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES)   # 이미지는 request.FILES로 받음
        if form.is_valid():
            idea = form.save(commit=False)
            idea.author = request.user
            idea.save()
            return redirect('ideas:detail', pk=idea.pk)    # 기능 15
    else:
        form = IdeaForm()
    return render(request, 'ideas/idea_form.html', {'form': form})


@login_required
def idea_update(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES, instance=idea)
        if form.is_valid():
            form.save()
            return redirect('ideas:detail', pk=idea.pk)    # 기능 15
    else:
        form = IdeaForm(instance=idea)    # 기능 9: 기존 내용 pre-fill
    return render(request, 'ideas/idea_form.html', {'form': form, 'idea': idea})


@login_required
@require_POST
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    idea.delete()
    return redirect('ideas:list')


# 기능 3, 8: 찜하기 토글 (AJAX)
@login_required
@require_POST
def idea_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    star, created = IdeaStar.objects.get_or_create(user=request.user, idea=idea)
    if not created:        # 이미 찜한 상태였으면 취소
        star.delete()
    return JsonResponse({'starred': created, 'star_count': idea.stars.count()})


# 기능 4: 관심도 +/- (AJAX)
@login_required
@require_POST
def idea_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.POST.get('action') == 'up':
        idea.interest += 1
    elif request.POST.get('action') == 'down':
        idea.interest -= 1
    idea.save(update_fields=['interest'])
    return JsonResponse({'interest': idea.interest})


# ===== 개발툴 =====

def devtool_list(request):
    devtools = DevTool.objects.all().order_by('name')
    return render(request, 'ideas/devtool_list.html', {'devtools': devtools})


def devtool_detail(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    ideas = devtool.ideas.all().order_by('-created_at')   # 기능 12: 이 개발툴을 쓰는 아이디어
    return render(request, 'ideas/devtool_detail.html', {'devtool': devtool, 'ideas': ideas})


@login_required
def devtool_create(request):
    if request.method == 'POST':
        form = DevToolForm(request.POST)
        if form.is_valid():
            devtool = form.save()
            return redirect('ideas:devtool_detail', pk=devtool.pk)   # 기능 15
    else:
        form = DevToolForm()
    return render(request, 'ideas/devtool_form.html', {'form': form})


@login_required
def devtool_update(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    if request.method == 'POST':
        form = DevToolForm(request.POST, instance=devtool)
        if form.is_valid():
            form.save()
            return redirect('ideas:devtool_detail', pk=devtool.pk)   # 기능 15
    else:
        form = DevToolForm(instance=devtool)    # 기능 14: pre-fill
    return render(request, 'ideas/devtool_form.html', {'form': form, 'devtool': devtool})


@login_required
@require_POST
def devtool_delete(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    devtool.delete()
    return redirect('ideas:devtool_list')
