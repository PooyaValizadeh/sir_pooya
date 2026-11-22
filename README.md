# Jadi.net Clone — Django

یک بازسازی کامل از ظاهر و ساختار سایت [jadi.net](https://jadi.net) با فریم‌ورک Django.

## ویژگی‌ها

- ظاهر تقریباً یکسان با jadi.net (رنگ پس‌زمینه `#f7f7de`، لینک‌ها `#21759b`، دکمه جستجو تیره)
- فونت Vazirmatn و چیدمان کامل RTL
- مدل‌های نوشته، دسته‌بندی، برچسب، پادکست، نظر، صفحه ثابت، بلاگرول
- پنل ادمین کامل فارسی
- جستجو، صفحه‌بندی، سایدبار با Blogroll و «سال‌ها پیش در چنین روزی»
- داده‌های نمونه آماده

## نصب و اجرا

```bash
cd jadi_django
python3 -m pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py load_sample_data
python3 manage.py runserver
```

سپس مرورگر را باز کنید: http://127.0.0.1:8000/

### پنل مدیریت
- آدرس: http://127.0.0.1:8000/admin/
- کاربر: `admin`
- رمز: `admin123`

## ساختار پروژه

```
jadi_django/
├── config/          # تنظیمات پروژه
├── blog/            # اپ اصلی وبلاگ
│   ├── models.py
│   ├── views.py
│   ├── admin.py
│   ├── templates/blog/
│   └── management/commands/load_sample_data.py
├── templates/       # base.html
├── static/css/      # style.css
├── manage.py
└── requirements.txt
```

## سفارشی‌سازی

- رنگ‌ها و استایل: `static/css/style.css`
- نام سایت: `config/settings.py` → `SITE_NAME` و `SITE_TAGLINE`
- محتوا: از پنل ادمین یا دستور `load_sample_data`
