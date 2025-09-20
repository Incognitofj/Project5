from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404
from .models import Article


def home(request):
    """Главная страница - список всех статей"""
    articles = Article.objects.all().order_by('-created_date')
    return render(request, 'home.html', {'articles': articles})


def get_article(request, article_id):
    """Показать конкретную статью"""
    article = get_object_or_404(Article, id=article_id)
    return render(request, 'article.html', {'article': article})


def create_post(request):
    """Создание новой статьи"""
    if request.user.is_anonymous:
        return redirect('/admin/login/?next=/article/new/')

    if request.method == "POST":
        form = {
            'text': request.POST.get("text", ""),
            'title': request.POST.get("title", "")
        }

        # Проверяем полученные данные
        errors = []

        if not form["text"] or not form["title"]:
            errors.append("Не все поля заполнены")

        # Проверка уникальности названия (регистронезависимая)
        if form["title"] and Article.objects.filter(title__iexact=form["title"]).exists():
            errors.append("Статья с таким названием уже существует")

        if not errors:
            # Если ошибок нет - создаем новую запись
            article = Article.objects.create(
                text=form["text"],
                title=form["title"],
                author=request.user
            )
            return redirect('get_article', article_id=article.id)
        else:
            # Если есть ошибки - возвращаем форму с ошибками
            form['errors'] = errors
            return render(request, 'create_post.html', {'form': form})

    else:
        return render(request, 'create_post.html', {})