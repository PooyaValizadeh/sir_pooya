
## نصب و اجرا

```bash
cd sir_pooya
python3 -m pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py load_sample_data
python3 manage.py runserver
````

## ساختار پروژه

```
sir_pooya/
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
