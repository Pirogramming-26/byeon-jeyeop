from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Director(models.Model):
    name = models.CharField('이름', max_length=50)

    class Meta:
        verbose_name = '감독'
        verbose_name_plural = '감독'

    def __str__(self):
        return self.name


class Review(models.Model):
    GENRE_CHOICES = [
        ('action', '액션'),
        ('comedy', '코미디'),
        ('drama', '드라마'),
        ('romance', '로맨스'),
        ('thriller', '스릴러'),
        ('horror', '공포'),
        ('sf', 'SF'),
        ('fantasy', '판타지'),
        ('animation', '애니메이션'),
    ]

    title = models.CharField('영화 제목', max_length=100)
    release_year = models.PositiveIntegerField('개봉 년도')
    director = models.ForeignKey(
        Director,
        on_delete=models.PROTECT,
        related_name='reviews',
        verbose_name='감독',
    )
    actors = models.CharField('주연', max_length=200)
    genre = models.CharField('장르', max_length=20, choices=GENRE_CHOICES)
    rating = models.DecimalField(
        '별점',
        max_digits=2,
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        help_text='0.0 ~ 5.0 사이로 입력하세요.',
    )
    running_time = models.PositiveIntegerField('러닝타임', help_text='분 단위로 입력하세요. (예: 148)')
    content = models.TextField('리뷰 내용')

    class Meta:
        verbose_name = '리뷰'
        verbose_name_plural = '리뷰'

    def __str__(self):
        return self.title

    # 148 -> 2시간 28분
    def running_time_display(self):
        hour = self.running_time // 60
        minute = self.running_time % 60
        return f'{hour}시간 {minute}분'
