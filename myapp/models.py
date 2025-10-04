from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Номи китоб")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Муаллиф")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Нарх")
    quantity = models.PositiveIntegerField(verbose_name="Миқдор")
    image = models.ImageField(upload_to='books/', null=True, blank=True, verbose_name="Сурат")

    def __str__(self):
        return self.title
