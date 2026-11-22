from django.conf import settings
from .models import BlogRoll, Post
from datetime import datetime, timedelta
from django.utils import timezone


def site_info(request):
    """اطلاعات مشترک برای همه تمپلیت‌ها (سایدبار و هدر)"""
    blogroll = BlogRoll.objects.filter(is_active=True)
    
    # سال‌ها پیش در چنین روزی
    today = timezone.now().date()
    years_ago = []
    for years in range(1, 15):
        try:
            past_date = today.replace(year=today.year - years)
            posts = Post.objects.filter(
                is_published=True,
                published_at__date=past_date
            )[:3]
            for p in posts:
                years_ago.append(p)
        except ValueError:
            # 29 فوریه در سال‌های غیرکبیسه
            pass

    return {
        'SITE_NAME': getattr(settings, 'SITE_NAME', 'پویا'),
        'SITE_TAGLINE': getattr(settings, 'SITE_TAGLINE', 'در دفاع از ماشین های برداری'),
        'SITE_DESCRIPTION': getattr(settings, 'SITE_DESCRIPTION', ''),
        'blogroll': blogroll,
        'years_ago_posts': years_ago[:5],
    }
