from django.shortcuts import render, redirect, get_object_or_404
from .models import Article, Comment


def index(request):
    article, _ = Article.objects.get_or_create(title='Тестовая статья')
    return redirect('article', pk=article.pk)


def article(request, pk):
    article_obj = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        text = request.POST.get('text', '').strip()
        if text:
            Comment.objects.create(article=article_obj, text=text)
        return redirect('article', pk=article_obj.pk)

    return render(request, 'index.html', {
        'article': article_obj,
        'comments': article_obj.comment_set.order_by('-id'),
    })
