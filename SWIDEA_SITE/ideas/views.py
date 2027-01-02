from django.contrib.auth.decorators import login_required
from django.db.models import Count, F
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .forms import IdeaForm
from .models import Idea, IdeaStar


def idea_list(request):
    sort = request.GET.get('sort', 'latest')
    ideas = Idea.objects.all()

    if sort == 'star':
        # 찜 개수는 모델에 없으므로 annotate로 세어서 정렬한다
        ideas = ideas.annotate(star_count=Count('stars')).order_by('-star_count', '-pk')
    elif sort == 'name':
        ideas = ideas.order_by('title', 'pk')
    elif sort == 'oldest':
        ideas = ideas.order_by('pk')
    else:
        sort = 'latest'
        ideas = ideas.order_by('-pk')

    # 로그인한 사용자가 찜한 아이디어 번호들
    starred_ids = []
    if request.user.is_authenticated:
        starred_ids = list(request.user.stars.values_list('idea_id', flat=True))

    context = {
        'ideas': ideas,
        'sort': sort,
        'starred_ids': starred_ids,
    }
    return render(request, 'ideas/idea_list.html', context)


def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    is_starred = request.user.is_authenticated and idea.stars.filter(user=request.user).exists()
    return render(request, 'ideas/idea_detail.html', {'idea': idea, 'is_starred': is_starred})


@login_required
def idea_create(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES)
        if form.is_valid():
            idea = form.save()
            return redirect('ideas:detail', pk=idea.pk)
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
            return redirect('ideas:detail', pk=pk)
    else:
        form = IdeaForm(instance=idea)  # 기존 내용을 채워서 보여준다
    return render(request, 'ideas/idea_form.html', {'form': form, 'idea': idea})


@login_required
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        idea.delete()
        return redirect('ideas:list')
    # 주소로 직접 들어오면 삭제하지 않고 디테일 페이지로 보낸다
    return redirect('ideas:detail', pk=pk)


# 찜 토글 (AJAX)
@login_required
@require_POST
def idea_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    star, created = IdeaStar.objects.get_or_create(user=request.user, idea=idea)
    if not created:  # 이미 찜한 상태였으면 취소
        star.delete()
    return JsonResponse({'is_starred': created})


# 관심도 +/- (AJAX)
@login_required
@require_POST
def idea_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    action = request.POST.get('action')
    if action == 'up':
        Idea.objects.filter(pk=pk).update(interest=F('interest') + 1)
    elif action == 'down':
        # 관심도는 0보다 작아지지 않는다
        Idea.objects.filter(pk=pk, interest__gt=0).update(interest=F('interest') - 1)
    else:
        return JsonResponse({'error': '잘못된 요청입니다.'}, status=400)
    idea.refresh_from_db()
    return JsonResponse({'interest': idea.interest})
