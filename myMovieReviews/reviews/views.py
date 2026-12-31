from django.shortcuts import render, get_object_or_404
from .models import Director, Review

# 정렬 옵션: 화면에서 보낸 값 → order_by에 넣을 필드
SORT_OPTIONS = {
    'title': 'title',              # 제목순 (가나다)
    'rating': '-rating',           # 별점순 (높은 순)
    'running_time': '-running_time',  # 러닝타임순 (긴 순)
}


def review_list(request):
    # <form method="get">으로 보낸 값 읽기 (없으면 기본값)
    sort = request.GET.get('sort', 'title')
    genre = request.GET.get('genre', '')
    q = request.GET.get('q', '').strip()

    reviews = Review.objects.all()

    # 장르 선택 (빈 값이면 전체)
    if genre:
        reviews = reviews.filter(genre=genre)

    # 제목 검색 (챌린지)
    if q:
        reviews = reviews.filter(title__contains=q)

    # 정렬 (장르, 검색 결과에 함께 적용)
    if sort not in SORT_OPTIONS:
        sort = 'title'
    reviews = reviews.order_by(SORT_OPTIONS[sort], 'title')

    context = {
        'reviews': reviews,
        'genre_choices': Review.Genre.choices,
        'sort': sort,
        'genre': genre,
        'q': q,
    }
    return render(request, 'reviews/review_list.html', context)


def review_detail(request, pk):
    review = get_object_or_404(Review, pk=pk)
    return render(request, 'reviews/review_detail.html', {'review': review})


def director_detail(request, pk):
    director = get_object_or_404(Director, pk=pk)
    # related_name='reviews'로 이 감독의 영화 목록 가져오기
    reviews = director.reviews.all().order_by('release_year')
    return render(request, 'reviews/director_detail.html', {
        'director': director,
        'reviews': reviews,
    })
