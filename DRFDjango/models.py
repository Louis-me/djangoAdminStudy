from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.


class Book(models.Model):
    title = models.CharField(max_length=32)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    pub_date = models.DateField()
    # 关联出版社一对多，意思就是一个出版社可以有印刷多本书
    publish = models.ForeignKey("Publish", on_delete=models.CASCADE, default=None)
    # 多对多，意思就是多个作者可以编写多本书
    authors = models.ManyToManyField("Author")

    def __str__(self):
        return self.title


# 出版商
class Publish(models.Model):
    name = models.CharField(max_length=32)
    city = models.CharField(max_length=64)
    email = models.EmailField()

    def __str__(self):
        return self.name


class Author(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    age = models.IntegerField()
    # 改为可为空了
    au_detail = models.OneToOneField(
        'AuthorDetail',
        on_delete=models.SET_NULL,
        null=True,  # 允许数据库存储NULL
        blank=True,  # 允许表单验证为空
        related_name='author'
    )


class AuthorDetail(models.Model):
    GENDER_CHOICES = (
        (0, '女'),
        (1, '男'),
        (2, '保密')
    )

    gender = models.SmallIntegerField(choices=GENDER_CHOICES)
    tel = models.CharField(max_length=20)
    addr = models.CharField(max_length=100)
    birthday = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)