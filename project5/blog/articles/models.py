from django.db import models
from django.contrib.auth.models import User

class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    text = models.TextField(verbose_name="Текст статьи")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
    created_date = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")


    def __str__(self):
        return self.title

    def get_excerpt(self):
        if len(self.text) > 140:  # Исправлено: правильный синтаксис if-else
            return self.text[:140] + "..."
        else:
            return self.text

    class Meta:
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"
# Create your models here.
