from django import forms
from .models import Idea, DevTool


class IdeaForm(forms.ModelForm):
    class Meta:
        model = Idea
        # 기능 5: title, image, content, interest, devtool (devtool은 목록에서 선택)
        fields = ('title', 'image', 'content', 'interest', 'devtool')


class DevToolForm(forms.ModelForm):
    class Meta:
        model = DevTool
        # 기능 11: name, kind, content
        fields = ('name', 'kind', 'content')
