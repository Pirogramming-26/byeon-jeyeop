from django.db import models


class DevTool(models.Model):
    name = models.CharField('이름', max_length=50)
    kind = models.CharField('종류', max_length=50)
    content = models.TextField('설명')

    class Meta:
        verbose_name = '개발툴'
        verbose_name_plural = '개발툴'

    def __str__(self):
        return self.name
