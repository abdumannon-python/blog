#!/bin/bash

echo "=================================="
echo "Blog Platform - O'rnatish boshlandi"
echo "=================================="

# Virtual muhit yaratish
echo ""
echo "1. Virtual muhit yaratilmoqda..."
python3 -m venv venv

# Virtual muhitni aktivlashtirish
echo ""
echo "2. Virtual muhit aktivlashtirilmoqda..."
source venv/bin/activate

# Paketlarni o'rnatish
echo ""
echo "3. Kerakli paketlar o'rnatilmoqda..."
pip install --upgrade pip
pip install -r requirements.txt

# Migratsiyalar
echo ""
echo "4. Ma'lumotlar bazasi migratsiyalari bajarilmoqda..."
python manage.py makemigrations
python manage.py migrate

# Superuser yaratish
echo ""
echo "5. Superuser yaratish (Admin panel uchun):"
python manage.py createsuperuser

# Test ma'lumotlarni yuklash
echo ""
echo "6. Test ma'lumotlar yuklanmoqda..."
python manage.py seed_data

echo ""
echo "=================================="
echo "✅ O'rnatish muvaffaqiyatli yakunlandi!"
echo "=================================="
echo ""
echo "Serverni ishga tushirish uchun:"
echo "  python manage.py runserver"
echo ""
echo "API dokumentatsiya:"
echo "  - Swagger: http://127.0.0.1:8000/swagger/"
echo "  - Redoc: http://127.0.0.1:8000/redoc/"
echo ""
echo "Test foydalanuvchilar:"
echo "  - alisher_dev / testpass123"
echo "  - nodira_writer / testpass123"
echo "  - sardor_blogger / testpass123"
echo ""
