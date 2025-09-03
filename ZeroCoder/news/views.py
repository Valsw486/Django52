from django.shortcuts import render
from .models import News_post

def home(request):
    news = News_post.objects.select_related('author').all().order_by('-pub_date')
    return render(request, 'news/news.html', {'news': news})