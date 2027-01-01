from django.conf import settings
from django.db import models
from devtools.models import DevTool


class Idea(models.Model):
    title = models.CharField('제목', max_length=100)
    image = models.ImageField('이미지', upload_to='ideas/')
    content = models.TextField('내용')
    interest = models.PositiveIntegerField('관심도', default=0)
    # 개발툴이 삭제되어도 아이디어는 남긴다
    devtool = models.ForeignKey(
        DevTool,
        on_delete=models.SET_NULL,
        null=True,
        related_name='ideas',
        verbose_name='개발툴',
    )
    created_at = models.DateTimeField('등록일', auto_now_add=True)

    class Meta:
        verbose_name = '아이디어'
        verbose_name_plural = '아이디어'

    def __str__(self):
        return self.title


class IdeaStar(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='stars')
    idea = models.ForeignKey(Idea, on_delete=models.CASCADE, related_name='stars')

    class Meta:
        verbose_name = '찜'
        verbose_name_plural = '찜'
        # 한 사람이 같은 아이디어를 두 번 찜할 수 없다
        constraints = [
            models.UniqueConstraint(fields=['user', 'idea'], name='unique_idea_star'),
        ]

    def __str__(self):
        return f'{self.user} - {self.idea}'
