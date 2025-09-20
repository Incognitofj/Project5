from django.contrib import admin
from django.urls import path, include
from articles import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),  # Главная страница
    path('article/<int:article_id>/', views.get_article, name='get_article'),  # Просмотр статьи
    path('article/new/', views.create_post, name='create_post'),  # Создание статьи
]