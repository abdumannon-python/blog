from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from blog.models import Post, Comment
import random

User = get_user_model()

class Command(BaseCommand):
    help = 'Ma\'lumotlar bazasini test ma\'lumotlar bilan to\'ldirish'

    def handle(self, *args, **kwargs):
        self.stdout.write('Ma\'lumotlar bazasini tozalash...')
        
        # Eski ma'lumotlarni o'chirish
        Post.objects.all().delete()
        Comment.objects.all().delete()
        User.objects.filter(is_superuser=False).delete()
        
        self.stdout.write('Test foydalanuvchilarni yaratish...')
        
        # 3 ta foydalanuvchi yaratish
        users_data = [
            {'username': 'alisher_dev', 'first_name': 'Alisher', 'last_name': 'Karimov', 
             'bio': 'Backend dasturchi. Python va Django bo\'yicha mutaxassis.'},
            {'username': 'nodira_writer', 'first_name': 'Nodira', 'last_name': 'Saidova',
             'bio': 'Professional yozuvchi va blogger. Texnologiya va ta\'lim sohasida faol.'},
            {'username': 'sardor_blogger', 'first_name': 'Sardor', 'last_name': 'Toshmatov',
             'bio': 'IT blogger va dasturlash bo\'yicha o\'qituvchi. 5 yillik tajriba.'}
        ]
        
        users = []
        for user_data in users_data:
            user = User.objects.create_user(
                username=user_data['username'],
                email=f"{user_data['username']}@example.com",
                password='testpass123',
                first_name=user_data['first_name'],
                last_name=user_data['last_name'],
                bio=user_data['bio']
            )
            users.append(user)
            self.stdout.write(f'✓ Foydalanuvchi yaratildi: {user.username}')
        
        self.stdout.write('\nPostlar yaratish...')
        
        # Post nomlari va kontentlari
        posts_data = [
            # Alisher posts
            ('Django ORM: To\'liq qo\'llanma', 'Django ORM (Object-Relational Mapping) - bu Django frameworkining eng kuchli qismlaridan biri. U SQL so\'rovlarini Python kodiga o\'girib beradi va ma\'lumotlar bazasi bilan ishlashni juda osonlashtiradi. Ushbu maqolada biz Django ORM ning asosiy funksiyalarini ko\'rib chiqamiz.'),
            ('RESTful API yaratish: Best Practices', 'RESTful API yaratishda bir qancha muhim tamoyillarni bilish kerak. Birinchi navbatda, API endpoint\'laringiz aniq va tushunarli bo\'lishi kerak. HTTP metodlarini to\'g\'ri ishlatish, xatoliklar bilan to\'g\'ri ishlash va authentication tizimini to\'g\'ri qo\'llash muhim.'),
            ('PostgreSQL vs MySQL: Qaysi birini tanlash kerak?', 'Ma\'lumotlar bazasini tanlash loyihangiz uchun muhim qaror. PostgreSQL ko\'proq xususiyatlarga ega va murakkab so\'rovlarni yaxshi bajaradi. MySQL esa sodda va tezkor. Har birining o\'z afzalliklari bor.'),
            ('Docker bilan ishlash asoslari', 'Docker - bu konteynerizatsiya texnologiyasi bo\'lib, ilovalaringizni bir muhitdan ikkinchisiga oson ko\'chirish imkonini beradi. Docker image va container tushunchalarini tushunish muhim.'),
            ('Python decorators: Kengaytirilgan qo\'llanma', 'Python decorators - bu funksiyalarni o\'zgartirish uchun ishlatiladigan pattern. @decorator sintaksisi yordamida funksiyaga qo\'shimcha xususiyatlar berish mumkin. Bu kodni qayta ishlatish uchun juda qulay.'),
            
            # Nodira posts
            ('Dasturlashni qayerdan boshlash kerak?', 'Ko\'pchilik yangi boshlanuvchilar qaysi dasturlash tilini o\'rganish kerakligini so\'rashadi. Mening maslahatim - birinchi navbatda Python yoki JavaScript ni tanlang. Bu tillar sintaksisi sodda va keng qo\'llaniladi.'),
            ('IT sohasida muvaffaqiyatli bo\'lish yo\'llari', 'IT sohasida muvaffaqiyatga erishish uchun doimiy o\'rganish muhim. Yangi texnologiyalarni kuzatib boring, open source loyihalarga hissa qo\'shing va o\'z portfolio\'ingizni yarating.'),
            ('Freelance dasturchi sifatida ishlash', 'Freelance dasturchi bo\'lish erkinlik beradi, lekin o\'z qiyinchiliklari ham bor. Mijozlar bilan to\'g\'ri muloqot qilish, vaqtni to\'g\'ri rejalashtirish va o\'z brendingizni yaratish kerak.'),
            ('Texnologiya va ta\'lim: Kelajak qanday?', 'Texnologiya ta\'lim sohasini tubdan o\'zgartirmoqda. Online kurslar, AI yordamchilari va virtual realite yangi ta\'lim usullarini taqdim etmoqda.'),
            ('Qanday qilib samarali blog yozish mumkin', 'Blog yozish - bu san\'at. Maqolangiz qiziqarli, foydali va o\'qish uchun qulay bo\'lishi kerak. Sarlavhaga alohida e\'tibor bering va muntazam yozing.'),
            
            # Sardor posts
            ('Git va GitHub: Amaliy qo\'llanma', 'Git - bu versiya nazorati tizimi. GitHub esa kodingizni saqlash va boshqalar bilan hamkorlik qilish platformasi. Branch yaratish, commit qilish va pull request yuborish asosiy ko\'nikmalar.'),
            ('JavaScript ES6+ yangi xususiyatlari', 'ES6 JavaScript ga ko\'plab yangi xususiyatlar olib keldi: arrow functions, destructuring, spread operator, promises va boshqalar. Bu xususiyatlar kodni yozishni ancha osonlashtiradi.'),
            ('Web xavfsizligi: Asosiy tamoyillar', 'Web ilovalarni xavfsiz qilish juda muhim. XSS, CSRF, SQL injection kabi hujumlardan himoyalanish usullarini bilish kerak. HTTPS, input validation va secure cookies ishlatish zarur.'),
            ('React vs Vue: Qaysi biri yaxshiroq?', 'React va Vue ikkalasi ham mashhur frontend frameworklar. React Facebook tomonidan yaratilgan va komponent-asosli arxitekturaga ega. Vue esa o\'rganish uchun osonroq va dokumentatsiyasi juda yaxshi.'),
            ('Backend dasturlashni o\'rganish yo\'lxaritasi', 'Backend dasturchi bo\'lish uchun quyidagilarni o\'rganish kerak: dasturlash tili (Python/Node.js), ma\'lumotlar bazalari (SQL/NoSQL), API yaratish, authentication va deployment.')
        ]
        
        all_posts = []
        post_index = 0
        for user in users:
            for i in range(5):
                title, content = posts_data[post_index]
                post = Post.objects.create(
                    author=user,
                    title=title,
                    content=content,
                    view_count=random.randint(10, 500)
                )
                all_posts.append(post)
                self.stdout.write(f'✓ Post yaratildi: {post.title}')
                post_index += 1
        
        self.stdout.write('\nKommentariyalar yaratish...')
        
        # Kommentlar
        comments_templates = [
            'Juda foydali maqola! Rahmat.',
            'Bu mavzu bo\'yicha ko\'proq yozishingizni so\'rayman.',
            'Menga bu juda yordam berdi, rahmat!',
            'Zo\'r tushuntirgan ekansiz, ajoyib!',
            'Men ham shu yo\'lni tutmoqchiman.',
            'Qiziq ma\'lumot edi, davom eting!',
            'Savol: bu haqida batafsilroq yoza olasizmi?',
            'Juda tushunarli yozibsiz, rahmat!',
            'Bu yerda bir xatolik bor shekilli...',
            'O\'qish uchun vaqt topganim yaxshi bo\'ldi.',
            'Menga yangi bilim berdi bu maqola.',
            'Ajoyib kontent! Baham ko\'raman.',
            'Men ham shunday fikrdaman.',
            'Qo\'shimcha malumot beradigan resurs bormi?',
            'Keyingi maqolangizni kutaman!'
        ]
        
        # Har bir post uchun 3-5 ta komment
        comment_count = 0
        for post in all_posts:
            num_comments = random.randint(3, 5)
            used_comments = random.sample(comments_templates, num_comments)
            for comment_text in used_comments:
                commenter = random.choice(users)
                Comment.objects.create(
                    post=post,
                    author=commenter,
                    content=comment_text
                )
                comment_count += 1
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ Muvaffaqiyatli yakunlandi!'))
        self.stdout.write(self.style.SUCCESS(f'   - Foydalanuvchilar: {len(users)}'))
        self.stdout.write(self.style.SUCCESS(f'   - Postlar: {len(all_posts)}'))
        self.stdout.write(self.style.SUCCESS(f'   - Kommentlar: {comment_count}'))
        self.stdout.write(self.style.SUCCESS(f'\nLogin ma\'lumotlari:'))
        self.stdout.write('   Username: alisher_dev, Password: testpass123')
        self.stdout.write('   Username: nodira_writer, Password: testpass123')
        self.stdout.write('   Username: sardor_blogger, Password: testpass123')
