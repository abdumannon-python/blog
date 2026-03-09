@echo off
echo ==================================
echo Blog Platform - O'rnatish boshlandi
echo ==================================

REM Virtual muhit yaratish
echo.
echo 1. Virtual muhit yaratilmoqda...
python -m venv venv

REM Virtual muhitni aktivlashtirish
echo.
echo 2. Virtual muhit aktivlashtirilmoqda...
call venv\Scripts\activate

REM Paketlarni o'rnatish
echo.
echo 3. Kerakli paketlar o'rnatilmoqda...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Migratsiyalar
echo.
echo 4. Ma'lumotlar bazasi migratsiyalari bajarilmoqda...
python manage.py makemigrations
python manage.py migrate

REM Superuser yaratish
echo.
echo 5. Superuser yaratish (Admin panel uchun):
python manage.py createsuperuser

REM Test ma'lumotlarni yuklash
echo.
echo 6. Test ma'lumotlar yuklanmoqda...
python manage.py seed_data

echo.
echo ==================================
echo ✅ O'rnatish muvaffaqiyatli yakunlandi!
echo ==================================
echo.
echo Serverni ishga tushirish uchun:
echo   python manage.py runserver
echo.
echo API dokumentatsiya:
echo   - Swagger: http://127.0.0.1:8000/swagger/
echo   - Redoc: http://127.0.0.1:8000/redoc/
echo.
echo Test foydalanuvchilar:
echo   - alisher_dev / testpass123
echo   - nodira_writer / testpass123
echo   - sardor_blogger / testpass123
echo.
pause
