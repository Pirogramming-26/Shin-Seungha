from django.contrib.auth.forms import UserCreationForm
from .models import User


# 기능 17: 회원가입 폼 (UserCreationForm 상속, 닉네임도 함께 입력)
class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'nickname')
