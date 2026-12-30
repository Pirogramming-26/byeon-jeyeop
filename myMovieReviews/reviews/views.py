from django.shortcuts import render, get_object_or_404
from .models import Director, Review


def review_list(request):
    genre = request.GET.get('genre', '')
    sort = request.GET.get('sort', 'title')

    reviews = Review.objects.all()

    # 장르를 고르면 그 장르만 남긴다
    if genre:
        reviews = reviews.filter(genre=genre)

    if sort == 'rating':
        reviews = reviews.order_by('-rating')
    elif sort == 'running_time':
        reviews = reviews.order_by('-running_time')
    else:
        reviews = reviews.order_by('title')

    context = {
        'reviews': reviews,
        'genres': Review.GENRE_CHOICES,
        'genre': genre,
        'sort': sort,
    }
    return render(request, 'reviews/review_list.html', context)


def review_detail(request, pk):
    review = get_object_or_404(Review, pk=pk)
    return render(request, 'reviews/review_detail.html', {'review': review})


def director_detail(request, pk):
    director = get_object_or_404(Director, pk=pk)
    return render(request, 'reviews/director_detail.html', {'director': director})
