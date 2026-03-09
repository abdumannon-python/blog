# Blog Platform - DRF asosida

6-oy imtihoni uchun Django Rest Framework asosida yaratilgan to'liq ishlaydigan blog platforma.

## 📋 Loyiha haqida

Bu loyiha Django Rest Framework (DRF) yordamida yaratilgan zamonaviy blog platformasi bo'lib, quyidagi asosiy funksiyalarni o'z ichiga oladi:

- 🔐 JWT autentifikatsiya tizimi
- 📝 Post yaratish, o'qish, tahrirlash, o'chirish (CRUD)
- 💬 Kommentariyalar tizimi
- ⭐ Sevimli postlar
- 👀 Oxirgi ko'rilgan postlar
- 🔍 Qidiruv va filtrlash
- 👍 Like/Dislike tizimi (Bonus)
- 📄 Pagination
- 📚 Swagger/Redoc dokumentatsiya

## 🛠️ Texnologiyalar

- **Backend:** Django 4.2.7
- **API Framework:** Django Rest Framework 3.14.0
- **Autentifikatsiya:** JWT (djangorestframework-simplejwt)
- **Dokumentatsiya:** drf-yasg (Swagger/Redoc)
- **Ma'lumotlar bazasi:** SQLite (ishlab chiqish uchun)

## 📦 O'rnatish

### 1. Repositoriyani clone qilish

```bash
git clone <repository-url>
cd blog_platform
```

### 2. Virtual muhit yaratish

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Kerakli paketlarni o'rnatish

```bash
pip install -r requirements.txt
```

### 4. Ma'lumotlar bazasini yaratish

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Superuser yaratish (admin panel uchun)

```bash
python manage.py createsuperuser
```

### 6. Test ma'lumotlarni yuklash

```bash
python manage.py seed_data
```

Bu buyruq 3 ta test foydalanuvchi, har biri uchun 5 tadan post va har bir post uchun kommentlar yaratadi.

**Test foydalanuvchilar:**
- Username: `alisher_dev`, Password: `testpass123`
- Username: `nodira_writer`, Password: `testpass123`
- Username: `sardor_blogger`, Password: `testpass123`

### 7. Serverni ishga tushirish

```bash
python manage.py runserver
```

Server `http://127.0.0.1:8000/` manzilida ishga tushadi.

## 📖 API Dokumentatsiya

Loyihada Swagger va Redoc dokumentatsiya mavjud:

- **Swagger UI:** http://127.0.0.1:8000/swagger/
- **Redoc:** http://127.0.0.1:8000/redoc/

## 🔑 API Endpointlar

### Authentication (api/accounts/)

| Method | Endpoint | Tavsif | Autentifikatsiya |
|--------|----------|--------|-----------------|
| POST | `/api/accounts/register/` | Ro'yxatdan o'tish | Yo'q |
| POST | `/api/accounts/login/` | Login (JWT olish) | Yo'q |
| POST | `/api/accounts/token/refresh/` | Token yangilash | Yo'q |
| POST | `/api/accounts/logout/` | Logout | Ha |
| GET/PUT/PATCH | `/api/accounts/profile/` | Profil ko'rish/tahrirlash | Ha |
| POST | `/api/accounts/change-password/` | Parolni o'zgartirish | Ha |

### Posts (api/blog/posts/)

| Method | Endpoint | Tavsif | Autentifikatsiya |
|--------|----------|--------|-----------------|
| GET | `/api/blog/posts/` | Postlar ro'yxati | Yo'q |
| POST | `/api/blog/posts/` | Post yaratish | Ha |
| GET | `/api/blog/posts/{id}/` | Post batafsil | Yo'q |
| PUT/PATCH | `/api/blog/posts/{id}/` | Post tahrirlash | Ha (faqat muallif) |
| DELETE | `/api/blog/posts/{id}/` | Post o'chirish | Ha (faqat muallif) |
| POST | `/api/blog/posts/{id}/favorite/` | Sevimlilarga qo'shish | Ha |
| POST | `/api/blog/posts/{id}/unfavorite/` | Sevimlilardan o'chirish | Ha |
| POST | `/api/blog/posts/{id}/like/` | Like qo'yish | Ha |
| POST | `/api/blog/posts/{id}/dislike/` | Dislike qo'yish | Ha |
| DELETE | `/api/blog/posts/{id}/remove_reaction/` | Reakciyani olib tashlash | Ha |

### Comments (api/blog/comments/)

| Method | Endpoint | Tavsif | Autentifikatsiya |
|--------|----------|--------|-----------------|
| GET | `/api/blog/comments/` | Kommentlar ro'yxati | Yo'q |
| POST | `/api/blog/comments/` | Komment yozish | Ha |
| GET | `/api/blog/comments/{id}/` | Komment batafsil | Yo'q |
| PUT/PATCH | `/api/blog/comments/{id}/` | Komment tahrirlash | Ha (faqat muallif) |
| DELETE | `/api/blog/comments/{id}/` | Komment o'chirish | Ha (faqat muallif) |

### Qo'shimcha (api/blog/)

| Method | Endpoint | Tavsif | Autentifikatsiya |
|--------|----------|--------|-----------------|
| GET | `/api/blog/favorites/` | Sevimli postlar | Ha |
| GET | `/api/blog/recently-viewed/` | Oxirgi ko'rilgan postlar | Ha |

## 🔍 Qidiruv va Filtrlash

### Postlar bo'yicha qidiruv

```
GET /api/blog/posts/?search=django
```

Title yoki content bo'yicha qidiradi.

### Muallif bo'yicha filter

```
GET /api/blog/posts/?author=1
```

### Sana bo'yicha saralash

```
GET /api/blog/posts/?ordering=-created_at  # Yangilaridan eskisiga
GET /api/blog/posts/?ordering=created_at   # Eskilaridan yangisiga
```

### Pagination

```
GET /api/blog/posts/?page=1&page_size=10
```

## 💡 Foydalanish misollari

### 1. Ro'yxatdan o'tish

```bash
curl -X POST http://127.0.0.1:8000/api/accounts/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "SecurePass123",
    "password2": "SecurePass123",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### 2. Login (JWT token olish)

```bash
curl -X POST http://127.0.0.1:8000/api/accounts/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "password": "SecurePass123"
  }'
```

Response:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### 3. Post yaratish (JWT token bilan)

```bash
curl -X POST http://127.0.0.1:8000/api/blog/posts/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "title": "Mening birinchi postim",
    "content": "Bu juda qiziqarli kontent..."
  }'
```

### 4. Komment yozish

```bash
curl -X POST http://127.0.0.1:8000/api/blog/comments/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "post": 1,
    "content": "Juda foydali maqola!"
  }'
```

### 5. Sevimlilarga qo'shish

```bash
curl -X POST http://127.0.0.1:8000/api/blog/posts/1/favorite/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## 🏗️ Loyiha strukturasi

```
blog_platform/
├── blog_platform/          # Asosiy loyiha sozlamalari
│   ├── settings.py        # Django sozlamalari
│   ├── urls.py           # Asosiy URL konfiguratsiyasi
│   └── wsgi.py
├── accounts/              # Foydalanuvchi ilovasi
│   ├── models.py         # User modeli
│   ├── serializers.py    # User serializers
│   ├── views.py          # Authentication views
│   └── urls.py
├── blog/                  # Blog ilovasi
│   ├── models.py         # Post, Comment, Favorite, etc.
│   ├── serializers.py    # Blog serializers
│   ├── views.py          # Blog views
│   ├── permissions.py    # Custom permissions
│   ├── admin.py          # Admin konfiguratsiyasi
│   └── management/       # Management commands
│       └── commands/
│           └── seed_data.py
├── requirements.txt       # Python kutubxonalari
└── manage.py
```

## ✅ Bajarilgan talablar

### Asosiy funksiyalar
- ✅ JWT autentifikatsiya (access va refresh token)
- ✅ Ro'yxatdan o'tish, login, logout
- ✅ Profil ko'rish va tahrirlash
- ✅ Parolni o'zgartirish
- ✅ Post CRUD operatsiyalari
- ✅ Ruxsatlar (faqat muallif o'z postini tahrirlay oladi)
- ✅ Kommentariyalar tizimi
- ✅ Sevimli postlar
- ✅ Oxirgi ko'rilgan postlar (max 10 ta)
- ✅ Search va Filter
- ✅ Pagination
- ✅ Swagger/Redoc dokumentatsiya
- ✅ Xatoliklar tushunarli message bilan
- ✅ To'g'ri HTTP status kodlar

### Bonus funksiyalar
- ✅ View count (ko'rilganlar soni)
- ✅ Like/Dislike tizimi
- ✅ Soft delete
- ✅ Admin panel
- ✅ Test ma'lumotlar (3 user, 5 post har biri)

## 🔒 Xavfsizlik

- JWT token asosida autentifikatsiya
- Password hashing (Django default)
- Permission klaslar orqali ruxsatlar nazorati
- CSRF protection
- Input validation

## 🧪 Test qilish

Admin panel: http://127.0.0.1:8000/admin/
- Superuser yaratib admin panelga kiring
- Barcha modellarni ko'rish va boshqarish mumkin

Postman orqali test qilish uchun:
1. Swagger UI dan har bir endpointni sinab ko'ring
2. JWT tokenni oling va Authorization headerga qo'shing
3. CRUD operatsiyalarni bajaring

## 📝 Muhim eslatmalar

1. **Token muddati:**
   - Access token: 1 soat
   - Refresh token: 7 kun

2. **Pagination:**
   - Default: 10 ta element
   - O'zgartirish: `?page_size=20`

3. **Oxirgi ko'rilganlar:**
   - Maksimal 10 ta post saqlanadi
   - Yangi ko'rilgan post eski postni almashtiradi

4. **Soft delete:**
   - Post o'chirilganda bazadan o'chmayd
   - `is_deleted=True` bo'ladi

## 🚀 Production uchun tavsiyalar

1. `DEBUG = False` qiling
2. `SECRET_KEY` ni `.env` faylga o'tkazing
3. PostgreSQL yoki MySQL ishlatilsin
4. HTTPS ishlatilsin
5. CORS sozlansin
6. Rate limiting qo'shilsin
7. Media fayllar uchun AWS S3 yoki boshqa storage ishlatilsin

## 👨‍💻 Muallif

6-oy Django/DRF imtihoni loyihasi

## 📄 Litsenziya

Bu loyiha o'quv maqsadida yaratilgan.
