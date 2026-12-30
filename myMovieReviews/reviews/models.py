from django.db import models


class Director(models.Model):
    name = models.CharField('이름', max_length=50)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '감독'
        verbose_name_plural = '감독'


class Review(models.Model):
    # 장르: 직접 입력하지 않고 목록에서 고르게 하기 (choices)
    # 왼쪽 값은 DB에 저장되는 값, 오른쪽 값은 화면에 보이는 이름
    class Genre(models.TextChoices):
        ACTION = 'Action', 'Action'
        COMEDY = 'Comedy', 'Comedy'
        DRAMA = 'Drama', 'Drama'
        ROMANCE = 'Romance', 'Romance'
        SF = 'SF', 'SF'
        THRILLER = 'Thriller', 'Thriller'
        HORROR = 'Horror', 'Horror'
        ANIMATION = 'Animation', 'Animation'

    title = models.CharField('제목', max_length=100)
    release_year = models.PositiveIntegerField('개봉년도')
    # 감독 1명 : 리뷰 여러 개 (1:N)
    # related_name='reviews' 덕분에 감독 쪽에서 director.reviews.all()로 영화 목록을 가져올 수 있음
    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='감독',
    )
    actors = models.CharField('주연', max_length=200)
    genre = models.CharField('장르', max_length=20, choices=Genre.choices)
    rating = models.DecimalField('별점', max_digits=2, decimal_places=1)
    running_time = models.PositiveIntegerField('러닝타임(분)')  # 분 단위로 저장
    content = models.TextField('리뷰')

    def __str__(self):
        return self.title

    # 분 단위 러닝타임을 "2시간 28분"처럼 바꿔서 보여 주기
    def running_time_display(self):
        hours = self.running_time // 60     # 몫: 시간
        minutes = self.running_time % 60    # 나머지: 분
        if hours == 0:
            return f'{minutes}분'
        if minutes == 0:
            return f'{hours}시간'
        return f'{hours}시간 {minutes}분'

    class Meta:
        verbose_name = '리뷰'
        verbose_name_plural = '리뷰'
