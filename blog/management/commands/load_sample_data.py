from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from blog.models import Post, Category, Tag, BlogRoll, Page


class Command(BaseCommand):
    help = 'بارگذاری داده‌های نمونه شبیه '

    def handle(self, *args, **options):
        # Admin user
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('کاربر admin ساخته شد (رمز: admin123)'))

        author = User.objects.first()

        # Categories
        cat_podcast, _ = Category.objects.get_or_create(
            slug='podcast', defaults={'name': 'پادکست'}
        )
        cat_tech, _ = Category.objects.get_or_create(
            slug='tech', defaults={'name': 'تکنولوژی'}
        )

        # Tags
        tags_data = ['آی‌آی', 'ایران', 'لینوکس', 'آزادی', 'هوش مصنوعی']
        tags = {}
        for t in tags_data:
            tag, _ = Tag.objects.get_or_create(slug=t.replace(' ', '-'), defaults={'name': t})
            tags[t] = tag

        # Blogroll
        BlogRoll.objects.all().delete()
        blogroll_items = []
        for title, url, order in blogroll_items:
            BlogRoll.objects.create(title=title, url=url, order=order)

        # Pages
        Page.objects.get_or_create(
            slug='about',
            defaults={
                'title': 'تماس و درباره پویا',
                'content': ''' پویا ولی زاده برنامه‌نویس، نویسنده و فعال آزادی نرم‌افزار است.

برای ارتباط می‌توانید از شبکه‌های اجتماعی استفاده کنید.'''
            }
        )

        # Sample posts
        if Post.objects.count() == 0:
            now = timezone.now()
            posts_data = []

            for data in posts_data:
                tag_names = data.pop('tag_names', [])
                days = data.pop('days_ago', 0)
                published = now - timedelta(days=days)
                post = Post.objects.create(
                    author=author,
                    published_at=published,
                    is_published=True,
                    **data
                )
                for tn in tag_names:
                    if tn in tags:
                        post.tags.add(tags[tn])
                self.stdout.write(f'  نوشته: {post.title[:40]}...')

            self.stdout.write(self.style.SUCCESS(f'{len(posts_data)} نوشته نمونه ساخته شد.'))
        else:
            self.stdout.write('نوشته‌ها از قبل وجود دارند.')

        self.stdout.write(self.style.SUCCESS('داده‌های نمونه با موفقیت بارگذاری شدند.'))
