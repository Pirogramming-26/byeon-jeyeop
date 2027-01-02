from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .forms import DevToolForm
from .models import DevTool


def devtool_list(request):
    devtools = DevTool.objects.order_by('name')
    return render(request, 'devtools/devtool_list.html', {'devtools': devtools})


def devtool_detail(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    return render(request, 'devtools/devtool_detail.html', {'devtool': devtool})


@login_required
def devtool_create(request):
    if request.method == 'POST':
        form = DevToolForm(request.POST)
        if form.is_valid():
            devtool = form.save()
            return redirect('devtools:detail', pk=devtool.pk)
    else:
        form = DevToolForm()
    return render(request, 'devtools/devtool_form.html', {'form': form})


@login_required
def devtool_update(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    if request.method == 'POST':
        form = DevToolForm(request.POST, instance=devtool)
        if form.is_valid():
            form.save()
            return redirect('devtools:detail', pk=pk)
    else:
        form = DevToolForm(instance=devtool)  # 기존 내용을 채워서 보여준다
    return render(request, 'devtools/devtool_form.html', {'form': form, 'devtool': devtool})


@login_required
def devtool_delete(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    if request.method == 'POST':
        devtool.delete()
        return redirect('devtools:list')
    # 주소로 직접 들어오면 삭제하지 않고 디테일 페이지로 보낸다
    return redirect('devtools:detail', pk=pk)
