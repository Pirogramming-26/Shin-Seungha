from django.contrib import admin
from .models import Director, Review


@admin.register(Director)
class DirectorAdmin(admin.ModelAdmin):
    list_display = ('name', 'review_count')
    search_fields = ('name',)

    # 감독마다 등록된 영화 수 보여 주기 (related_name='reviews' 활용)
    @admin.display(description='등록된 영화 수')
    def review_count(self, obj):
        return obj.reviews.count()


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('title', 'director', 'genre', 'rating', 'running_time_display')
    list_filter = ('genre', 'director')
    search_fields = ('title', 'actors')   # 위쪽에 검색창 (제목, 주연으로 검색)
    ordering = ('-rating',)               # 별점 높은 순으로 기본 정렬