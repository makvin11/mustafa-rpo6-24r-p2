from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core_app.models import Category, City, Ad

CITIES = [
    'Алматы', 'Астана', 'Шымкент', 'Қарағанды', 'Актобе',
    'Тараз', 'Павлодар', 'Өскемен', 'Семей', 'Атырау',
]

CATEGORIES = [
    'Электроника', 'Авто', 'Недвижимость', 'Одежда',
    'Мебель', 'Работа', 'Услуги', 'Животные', 'Спорт', 'Разное',
]

ADS_DATA = [
    {
        'city': 'Алматы', 'category': 'Электроника',
        'title': 'iPhone 16 Pro Max 512GB Desert Titanium',
        'description': 'Продаю iPhone 16 Pro Max 512GB. Куплен месяц назад, состояние идеальное. Батарея 100%. Камера 48 Мп с новой системой управления, чип A18 Pro. Полный комплект: коробка, кабель USB-C, документы. Причина продажи — подарили второй.',
        'price': 620000, 'is_top': True,
        'image_url': 'https://images.unsplash.com/photo-1710795807674-c42cf8e2d8fd?w=700&q=80',
    },
    {
        'city': 'Алматы', 'category': 'Авто',
        'title': 'BMW 5 Series 530i 2023, M Sport пакет',
        'description': 'Продаю BMW 530i 2023 года с M Sport пакетом. Цвет Carbon Black Metallic. Пробег 14 000 км. Один владелец. Адаптивный круиз-контроль, кожаный салон Vernasca, подогрев всех сидений, Live Cockpit Professional. Сервисная история официального дилера.',
        'price': 28500000, 'is_top': True,
        'image_url': 'https://images.unsplash.com/photo-1555215695-3004980ad54e?w=700&q=80',
    },
    {
        'city': 'Астана', 'category': 'Недвижимость',
        'title': '3-комнатная квартира 92 кв.м, ЖК Riviera',
        'description': 'Продается квартира в ЖК Riviera. Площадь 92 кв.м. Евроремонт 2023 года. 14 этаж из 22. Панорамные окна, вид на реку Ишим. Кухня-гостиная 34 кв.м. Встроенная техника Bosch, кондиционеры во всех комнатах. Паркинг в подарок.',
        'price': 68000000, 'is_top': True,
        'image_url': 'https://images.unsplash.com/photo-1567496898669-ee935f5f647a?w=700&q=80',
    },
    {
        'city': 'Астана', 'category': 'Электроника',
        'title': 'MacBook Pro M4 Pro 16", 24GB/512GB',
        'description': 'MacBook Pro 16 дюймов с чипом M4 Pro. 24GB унифицированной памяти, 512GB SSD. Цвет Space Black. Куплен в декабре 2024, практически новый. Дисплей Liquid Retina XDR, батарея 100%. Полный комплект, гарантия до декабря 2025.',
        'price': 710000, 'is_top': False,
        'image_url': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=700&q=80',
    },
    {
        'city': 'Шымкент', 'category': 'Авто',
        'title': 'Toyota Land Cruiser 300 2022, белый перламутр',
        'description': 'Toyota Land Cruiser 300, 2022 год. Бензин 3.5L Twin Turbo, 409 л.с. Пробег 31 000 км. Комплектация GR Sport. Полный набор: пневмоподвеска, 10-дюймовый дисплей, JBL аудиосистема, 360-градусная камера. Не такси, один владелец.',
        'price': 72000000, 'is_top': True,
        'image_url': 'https://images.unsplash.com/photo-1606611013016-969c19ba27bb?w=700&q=80',
    },
    {
        'city': 'Шымкент', 'category': 'Мебель',
        'title': 'Кровать двуспальная Poliform MASTER, 200x200',
        'description': 'Двуспальная кровать Poliform MASTER размером 200x200 с мягким изголовьем. Обивка — натуральная замша цвета Tortora. Основание с ортопедическими ламелями. Куплена в 2023 году, использовалась в шоу-руме. Состояние отличное.',
        'price': 1450000, 'is_top': False,
        'image_url': 'https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=700&q=80',
    },
    {
        'city': 'Қарағанды', 'category': 'Работа',
        'title': 'Full-stack разработчик Python/React (Senior)',
        'description': 'Ищем Senior Full-stack разработчика. Стек: Python FastAPI, React 18, TypeScript, PostgreSQL, Redis, Docker. Требования: опыт от 4 лет, опыт с микросервисами. Задачи: разработка новой платформы с нуля. ЗП: 600 000 — 900 000 тг. Удаленно, официальное оформление.',
        'price': 0, 'is_top': True,
        'image_url': 'https://images.unsplash.com/photo-1587620962725-abab19836100?w=700&q=80',
    },
    {
        'city': 'Қарағанды', 'category': 'Спорт',
        'title': 'Велотренажер Technogym Bike, 2023',
        'description': 'Профессиональный велотренажер Technogym Bike. Подключается к Zwift, Strava, Apple Fitness+. 22-дюймовый дисплей, электрическая регулировка сопротивления. Практически новый, использовался 3 месяца. Причина продажи — переезд в другой город.',
        'price': 850000, 'is_top': False,
        'image_url': 'https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=700&q=80',
    },
    {
        'city': 'Актобе', 'category': 'Недвижимость',
        'title': 'Дом 280 кв.м с гаражом, район Нур',
        'description': 'Продается двухэтажный дом в районе Нур. Площадь 280 кв.м, участок 10 соток. 4 спальни, 3 санузла, кабинет. Гараж на 2 машины. Газовое отопление, тёплые полы на первом этаже. Чистовая отделка 2022 года. Все документы готовы.',
        'price': 95000000, 'is_top': False,
        'image_url': 'https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=700&q=80',
    },
    {
        'city': 'Актобе', 'category': 'Услуги',
        'title': 'Веб-разработка и дизайн сайтов под ключ',
        'description': 'Разрабатываем сайты, мобильные приложения и дизайн. Стек: Next.js, React Native, Django. Портфолио: 80+ проектов. Сроки: лендинг — 3 дня, корпоративный сайт — 2 недели, сложное приложение — по договору. Бесплатное ТЗ и прототип.',
        'price': 0, 'is_top': False,
        'image_url': '',
    },
    {
        'city': 'Тараз', 'category': 'Одежда',
        'title': 'Parka Canada Goose Expedition, размер M',
        'description': 'Парка Canada Goose Expedition, размер M. Цвет Black. Оригинал, куплена в Торонто. Пуховый наполнитель 625 fill power, сертификат подлинности. Носила один сезон, состояние отличное. Подходит до -40°C. Все замки работают идеально.',
        'price': 380000, 'is_top': False,
        'image_url': 'https://images.unsplash.com/photo-1539533018447-63fcce2678e3?w=700&q=80',
    },
    {
        'city': 'Тараз', 'category': 'Животные',
        'title': 'Британский вислоухий котёнок, 2 месяца',
        'description': 'Продается британский вислоухий котёнок. Мальчик, окрас голубой вискас. Родословная по линии родителей. Прививки по возрасту, ветпаспорт, обработка от паразитов. Очень ласковый, приучен к лотку. Покажем родителей.',
        'price': 90000, 'is_top': False,
        'image_url': 'https://images.unsplash.com/photo-1567808291548-fc3ee04dbcf0?w=700&q=80',
    },
    {
        'city': 'Павлодар', 'category': 'Электроника',
        'title': 'Samsung Galaxy Z Fold 6 512GB, Shadow Silver',
        'description': 'Samsung Galaxy Z Fold 6 512GB цвет Shadow Silver. Состояние идеальное, использовался 2 месяца. Защитное стекло и чехол Samsung в комплекте. Новый шарнир, ещё более тонкий корпус. Чип Snapdragon 8 Gen 3. Гарантия Samsung до июня 2025.',
        'price': 580000, 'is_top': False,
        'image_url': 'https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=700&q=80',
    },
    {
        'city': 'Павлодар', 'category': 'Работа',
        'title': 'Продакт-менеджер в IT компанию',
        'description': 'Ищем опытного Product Manager в растущую IT компанию. Требования: опыт PM от 3 лет, опыт работы с мобильными приложениями, знание Jira, Figma, понимание метрик. Ответственность за B2C продукт с 200 000 пользователями. ЗП: 450 000 тг.',
        'price': 0, 'is_top': False,
        'image_url': '',
    },
    {
        'city': 'Өскемен', 'category': 'Авто',
        'title': 'Audi Q8 e-tron 2023, электро, полный привод',
        'description': 'Audi Q8 e-tron 2023 года, полностью электрический. Запас хода 500 км. Пробег 11 000 км. Цвет Glacier White Metallic. Пакет S-line: спортивные сиденья, алюминиевые вставки, 21-дюймовые диски. Зарядный кабель AC и DC в комплекте.',
        'price': 52000000, 'is_top': True,
        'image_url': 'https://images.unsplash.com/photo-1617704548623-340376564e68?w=700&q=80',
    },
    {
        'city': 'Өскемен', 'category': 'Недвижимость',
        'title': 'Офис 120 кв.м, бизнес-центр Sunrise',
        'description': 'Сдается офис в бизнес-центре Sunrise. Площадь 120 кв.м. Открытая планировка, 2 переговорные комнаты, кухня. Вся мебель включена. Скоростной интернет 1 Гбит/с, видеонаблюдение, контроль доступа. Паркинг 3 места. Долгосрочная аренда.',
        'price': 2200000, 'is_top': False,
        'image_url': 'https://images.unsplash.com/photo-1497366216548-37526070297c?w=700&q=80',
    },
    {
        'city': 'Семей', 'category': 'Спорт',
        'title': 'Лыжный костюм Bogner Fire+Ice, размер L',
        'description': 'Лыжный костюм Bogner Fire+Ice, размер L. Куртка + штаны. Цвет Royal Blue. Мембрана 20 000 мм/20 000 г, утеплитель Thinsulate. Использовался 1 сезон. Все молнии и кнопки в идеальном состоянии. Подходит для -20°C.',
        'price': 320000, 'is_top': False,
        'image_url': 'https://images.unsplash.com/photo-1551524559-8af4e6624178?w=700&q=80',
    },
    {
        'city': 'Семей', 'category': 'Услуги',
        'title': 'Профессиональная фотосъемка и видео',
        'description': 'Фотограф и видеограф с опытом 6 лет. Свадьбы, корпоративы, реклама, предметная съемка. Оборудование Sony A7 IV, профессиональный свет, цветокоррекция. Галерея готова через 5 дней. Финальный монтаж видео — 2 недели. Работаю по всему Казахстану.',
        'price': 120000, 'is_top': False,
        'image_url': 'https://images.unsplash.com/photo-1542038784456-1ea8e935640e?w=700&q=80',
    },
    {
        'city': 'Атырау', 'category': 'Мебель',
        'title': 'Обеденный стол Minotti Williams + 8 стульев',
        'description': 'Итальянский обеденный стол Minotti Williams, столешница из мрамора Calacatta. Размер 280x100 см. В комплекте 8 стульев с обивкой Kvadrat. Куплен в 2022 году, состояние безупречное. Передаем с доставкой и сборкой.',
        'price': 4200000, 'is_top': False,
        'image_url': 'https://images.unsplash.com/photo-1556228453-efd6c1ff04f6?w=700&q=80',
    },
    {
        'city': 'Атырау', 'category': 'Разное',
        'title': 'Часы Rolex Submariner Date 126610LN',
        'description': 'Продаю Rolex Submariner Date 126610LN. Корпус Oystersteel, безель с черной керамической вставкой. Куплены в официальном бутике в 2023 году. Полный сет: часы, оригинальный браслет, коробка, документы. Состояние безупречное.',
        'price': 8900000, 'is_top': False,
        'image_url': 'https://images.unsplash.com/photo-1523170335258-f5ed11844a49?w=700&q=80',
    },
]


class Command(BaseCommand):
    help = 'Заполняет базу данных KaspiBoard'

    def handle(self, *args, **kwargs):
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@kaspiboard.kz', 'admin123')
            self.stdout.write(self.style.SUCCESS('Суперпользователь: admin / admin123'))

        seller, _ = User.objects.get_or_create(
            username='mustafa',
            defaults={
                'first_name': 'Мустафа',
                'last_name': 'Темирбаев',
                'email': 'mustafa@gmail.com',
            }
        )
        seller.set_password('admin123')
        seller.save()
        self.stdout.write(self.style.SUCCESS('Пользователь: mustafa / admin123'))

        for name in CITIES:
            City.objects.get_or_create(name=name)
        self.stdout.write(self.style.SUCCESS(f'Городов: {City.objects.count()}'))

        for name in CATEGORIES:
            Category.objects.get_or_create(name=name)
        self.stdout.write(self.style.SUCCESS(f'Категорий: {Category.objects.count()}'))

        count = 0
        for data in ADS_DATA:
            city = City.objects.get(name=data['city'])
            category = Category.objects.get(name=data['category'])
            if not Ad.objects.filter(title=data['title']).exists():
                Ad.objects.create(
                    author=seller,
                    city=city,
                    category=category,
                    title=data['title'],
                    description=data['description'],
                    price=data['price'],
                    is_top=data['is_top'],
                    is_moderated=True,
                    image_url=data.get('image_url', ''),
                )
                count += 1

        self.stdout.write(self.style.SUCCESS(f'Создано объявлений: {count}'))
        self.stdout.write(self.style.SUCCESS('KaspiBoard заполнен!'))
