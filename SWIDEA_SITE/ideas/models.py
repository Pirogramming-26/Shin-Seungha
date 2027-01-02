from django.conf import settings
from django.db import models


class DevTool(models.Model):
    name = models.CharField('이름', max_length=50)
    kind = models.CharField('종류', max_length=50)
    content = models.TextField('개발툴 설명')

    def __str__(self):
        return self.name


class Idea(models.Model):
    title = models.CharField('아이디어명', max_length=100)
    image = models.ImageField('Image', upload_to='ideas/')
    content = models.TextField('아이디어 설명')
    interest = models.IntegerField('아이디어 관심도', default=0)
    # 개발툴을 지워도 아이디어는 남도록 SET_NULL
    devtool = models.ForeignKey(
        DevTool, on_delete=models.SET_NULL, null=True,
        related_name='ideas', verbose_name='예상 개발툴',
    )
    # 챌린지(마이페이지)용 작성자
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='ideas',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# 기능 3: 찜하기 (사용자별로 따로 저장)
class IdeaStar(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='idea_stars')
    idea = models.ForeignKey(Idea, on_delete=models.CASCADE, related_name='stars')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # 한 사용자가 같은 아이디어를 두 번 찜할 수 없게
        constraints = [
            models.UniqueConstraint(fields=['user', 'idea'], name='unique_user_idea_star'),
        ]

    def __str__(self):
        return f'{self.user} ★ {self.idea}'
