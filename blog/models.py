from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField('نام', max_length=100)
    slug = models.SlugField(unique=True, allow_unicode=True)

    class Meta:
        verbose_name = 'دسته‌بندی'
        verbose_name_plural = 'دسته‌بندی‌ها'

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField('نام', max_length=50)
    slug = models.SlugField(unique=True, allow_unicode=True)

    class Meta:
        verbose_name = 'برچسب'
        verbose_name_plural = 'برچسب‌ها'

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField('عنوان', max_length=300)
    slug = models.SlugField(max_length=300, unique=True, allow_unicode=True)
    content = models.TextField('محتوا')
    excerpt = models.TextField('خلاصه', blank=True)
    author = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='posts', verbose_name='نویسنده'
    )
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='posts', verbose_name='دسته‌بندی'
    )
    tags = models.ManyToManyField(Tag, blank=True, related_name='posts', verbose_name='برچسب‌ها')
    audio_url = models.URLField('لینک فایل صوتی', blank=True)
    audio_duration = models.CharField('مدت زمان صوت', max_length=20, blank=True, help_text='مثال: 41:47')
    is_published = models.BooleanField('منتشر شده', default=True)
    is_podcast = models.BooleanField('پادکست است؟', default=False)
    created_at = models.DateTimeField('تاریخ ایجاد', auto_now_add=True)
    updated_at = models.DateTimeField('تاریخ به‌روزرسانی', auto_now=True)
    published_at = models.DateTimeField('تاریخ انتشار', null=True, blank=True)
    views = models.PositiveIntegerField('بازدید', default=0)

    class Meta:
        verbose_name = 'نوشته'
        verbose_name_plural = 'نوشته‌ها'
        ordering = ['-published_at', '-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog:post_detail', kwargs={'slug': self.slug})

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title, allow_unicode=True)
        if not self.excerpt and self.content:
            self.excerpt = self.content[:250] + '...'
        super().save(*args, **kwargs)


class BlogRoll(models.Model):
    title = models.CharField('عنوان', max_length=200)
    url = models.URLField('آدرس')
    order = models.PositiveIntegerField('ترتیب', default=0)
    is_active = models.BooleanField('فعال', default=True)

    class Meta:
        verbose_name = 'لینک بلاگرول'
        verbose_name_plural = 'بلاگرول'
        ordering = ['order']

    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    name = models.CharField('نام', max_length=100)
    email = models.EmailField('ایمیل', blank=True)
    body = models.TextField('متن نظر')
    is_approved = models.BooleanField('تأیید شده', default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'نظر'
        verbose_name_plural = 'نظرات'
        ordering = ['-created_at']

    def __str__(self):
        return f'نظر {self.name} روی {self.post.title}'


class Page(models.Model):
    title = models.CharField('عنوان', max_length=200)
    slug = models.SlugField(unique=True, allow_unicode=True)
    content = models.TextField('محتوا')
    is_published = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'صفحه'
        verbose_name_plural = 'صفحات'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog:page_detail', kwargs={'slug': self.slug})
