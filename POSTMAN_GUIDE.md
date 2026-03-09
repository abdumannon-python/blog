# Postman Test Qo'llanmasi

Blog Platform API ni Postman orqali test qilish uchun qo'llanma.

## 📥 Collection Import qilish

1. Postman dasturini oching
2. `Import` tugmasini bosing
3. `postman_collection.json` faylini tanlang
4. Collection import bo'ladi

## 🔧 Collection Variables

Collection import qilingandan keyin quyidagi o'zgaruvchilar avtomatik yaratiladi:

- `base_url`: http://127.0.0.1:8000
- `access_token`: (login qilgandan keyin avtomatik to'ldiriladi)
- `refresh_token`: (login qilgandan keyin avtomatik to'ldiriladi)

## 📝 Test Ketma-ketligi

### 1. AUTHENTICATION

#### a) Register (Ro'yxatdan o'tish)
- **Endpoint:** POST `/api/accounts/register/`
- **Body:**
```json
{
    "username": "test_user",
    "email": "test@example.com",
    "password": "testpass123",
    "password2": "testpass123",
    "first_name": "Test",
    "last_name": "User"
}
```
- **Response:** User ma'lumotlari va JWT tokenlar

#### b) Login
- **Endpoint:** POST `/api/accounts/login/`
- **Body:**
```json
{
    "username": "alisher_dev",
    "password": "testpass123"
}
```
- **Response:** Access va Refresh tokenlar
- **Avtomatik:** Tokenlar collection variables ga saqlanadi

#### c) Get Profile
- **Endpoint:** GET `/api/accounts/profile/`
- **Headers:** Authorization: Bearer {{access_token}}
- **Response:** Foydalanuvchi profil ma'lumotlari

#### d) Update Profile
- **Endpoint:** PATCH `/api/accounts/profile/`
- **Headers:** Authorization: Bearer {{access_token}}
- **Body:**
```json
{
    "first_name": "Updated",
    "last_name": "Name",
    "bio": "Yangi bio"
}
```

#### e) Change Password
- **Endpoint:** POST `/api/accounts/change-password/`
- **Headers:** Authorization: Bearer {{access_token}}
- **Body:**
```json
{
    "old_password": "testpass123",
    "new_password": "newpass123",
    "new_password2": "newpass123"
}
```

### 2. POSTS

#### a) Get All Posts (Login kerak emas)
- **Endpoint:** GET `/api/blog/posts/`
- **Response:** Barcha postlar ro'yxati

#### b) Get Posts with Search
- **Endpoint:** GET `/api/blog/posts/?search=django`
- **Query Params:**
  - `search`: qidiruv so'zi

#### c) Get Posts by Author
- **Endpoint:** GET `/api/blog/posts/?author=1`
- **Query Params:**
  - `author`: author ID

#### d) Get Posts with Ordering
- **Endpoint:** GET `/api/blog/posts/?ordering=-created_at`
- **Query Params:**
  - `ordering`: `-created_at` (yangi), `created_at` (eski)

#### e) Get Single Post
- **Endpoint:** GET `/api/blog/posts/1/`
- **Response:** Post batafsil ma'lumotlari
- **Avtomatik:** View count oshadi, recently viewed ga qo'shiladi

#### f) Create Post (Login kerak)
- **Endpoint:** POST `/api/blog/posts/`
- **Headers:** Authorization: Bearer {{access_token}}
- **Body:**
```json
{
    "title": "Yangi post sarlavhasi",
    "content": "Bu yerda post kontenti joylashadi..."
}
```

#### g) Update Post (Faqat muallif)
- **Endpoint:** PATCH `/api/blog/posts/1/`
- **Headers:** Authorization: Bearer {{access_token}}
- **Body:**
```json
{
    "title": "Yangilangan sarlavha",
    "content": "Yangilangan kontent"
}
```

#### h) Delete Post (Faqat muallif)
- **Endpoint:** DELETE `/api/blog/posts/1/`
- **Headers:** Authorization: Bearer {{access_token}}
- **Note:** Soft delete - post bazadan o'chmayd

### 3. POST ACTIONS

#### a) Add to Favorites
- **Endpoint:** POST `/api/blog/posts/1/favorite/`
- **Headers:** Authorization: Bearer {{access_token}}

#### b) Remove from Favorites
- **Endpoint:** POST `/api/blog/posts/1/unfavorite/`
- **Headers:** Authorization: Bearer {{access_token}}

#### c) Like Post
- **Endpoint:** POST `/api/blog/posts/1/like/`
- **Headers:** Authorization: Bearer {{access_token}}

#### d) Dislike Post
- **Endpoint:** POST `/api/blog/posts/1/dislike/`
- **Headers:** Authorization: Bearer {{access_token}}

#### e) Remove Reaction
- **Endpoint:** DELETE `/api/blog/posts/1/remove_reaction/`
- **Headers:** Authorization: Bearer {{access_token}}

### 4. COMMENTS

#### a) Get All Comments
- **Endpoint:** GET `/api/blog/comments/`

#### b) Get Comments by Post
- **Endpoint:** GET `/api/blog/comments/?post=1`
- **Query Params:**
  - `post`: post ID

#### c) Create Comment
- **Endpoint:** POST `/api/blog/comments/`
- **Headers:** Authorization: Bearer {{access_token}}
- **Body:**
```json
{
    "post": 1,
    "content": "Juda foydali maqola! Rahmat."
}
```

#### d) Update Comment (Faqat muallif)
- **Endpoint:** PATCH `/api/blog/comments/1/`
- **Headers:** Authorization: Bearer {{access_token}}
- **Body:**
```json
{
    "content": "Yangilangan komment"
}
```

#### e) Delete Comment (Faqat muallif)
- **Endpoint:** DELETE `/api/blog/comments/1/`
- **Headers:** Authorization: Bearer {{access_token}}

### 5. FAVORITES & RECENTLY VIEWED

#### a) Get My Favorites
- **Endpoint:** GET `/api/blog/favorites/`
- **Headers:** Authorization: Bearer {{access_token}}
- **Response:** Foydalanuvchining sevimli postlari

#### b) Get Recently Viewed
- **Endpoint:** GET `/api/blog/recently-viewed/`
- **Headers:** Authorization: Bearer {{access_token}}
- **Response:** Oxirgi 10 ta ko'rilgan post

## 🧪 Test Senariylari

### Senariy 1: Yangi foydalanuvchi
1. Register qiling
2. Login qiling (tokenlar avtomatik saqlanadi)
3. Profil ma'lumotlarini ko'ring
4. Profil ma'lumotlarini yangilang

### Senariy 2: Post bilan ishlash
1. Login qiling
2. Yangi post yarating
3. Yaratgan postingizni tahrirlang
4. Boshqa foydalanuvchining postiga komment yozing
5. Postni sevimlilarga qo'shing
6. Postga like qo'ying

### Senariy 3: Qidiruv va filter
1. Barcha postlarni ko'ring
2. "django" so'zi bo'yicha qidiring
3. Birinchi foydalanuvchi postlarini filterlang
4. Postlarni sana bo'yicha saralang

### Senariy 4: Kommentlar
1. Biror postni oching
2. Komment yozing
3. Kommentni tahrirlang
4. Kommentni o'chiring

## 📊 Expected Status Codes

| Action | Success Code | Error Codes |
|--------|-------------|-------------|
| GET | 200 OK | 404 Not Found |
| POST (create) | 201 Created | 400 Bad Request, 401 Unauthorized |
| PUT/PATCH | 200 OK | 400 Bad Request, 401 Unauthorized, 403 Forbidden |
| DELETE | 204 No Content | 401 Unauthorized, 403 Forbidden, 404 Not Found |

## 🔐 Authorization

Barcha protected endpointlar uchun:

```
Authorization: Bearer YOUR_ACCESS_TOKEN
```

Access token muddati: 1 soat
Refresh token muddati: 7 kun

Token muddati tugaganda:
1. `POST /api/accounts/token/refresh/` endpoint ga refresh token yuboriladi
2. Yangi access token olinadi
3. Collection variable yangilanadi

## ⚠️ Muhim Eslatmalar

1. **Token muddati:** Access token 1 soatdan keyin yaroqsiz bo'ladi
2. **Permissions:** O'z postini faqat muallif tahrirlashi/o'chirishi mumkin
3. **Soft delete:** O'chirilgan postlar bazadan o'chmaydi
4. **View count:** Har safar postni ochganda counter oshadi
5. **Recently viewed:** Maksimal 10 ta post saqlanadi

## 🐛 Troubleshooting

### 401 Unauthorized
- Token muddati tugagan bo'lishi mumkin
- Refresh token orqali yangi access token oling
- Yoki qaytadan login qiling

### 403 Forbidden
- Boshqa foydalanuvchining postini tahrirlashga urinmoqdasiz
- Faqat o'z postingizni tahrirlashingiz mumkin

### 400 Bad Request
- Ma'lumotlar formati noto'g'ri
- Required fieldlar to'ldirilmagan
- Response da xatolik xabari ko'rsatiladi

## 📞 Test ma'lumotlar

```
Username: alisher_dev
Password: testpass123

Username: nodira_writer
Password: testpass123

Username: sardor_blogger
Password: testpass123
```

Har bir foydalanuvchi 5 tadan post va ko'plab kommentlarga ega.
