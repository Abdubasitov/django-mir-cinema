from django.db import models
from datetime import timedelta


class Genre(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название")
    slug = models.SlugField(unique=True, verbose_name="Слаг")

    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанры"
        ordering = ['name']

    def __str__(self):
        return self.name


class Film(models.Model):
    STATUS_NOW = 'now'
    STATUS_SOON = 'soon'
    STATUS_ARCHIVE = 'archive'
    STATUS_CHOICES = [
        (STATUS_NOW, 'В прокате'),
        (STATUS_SOON, 'Скоро'),
        (STATUS_ARCHIVE, 'Архив'),
    ]

    LANGUAGE_RU = 'RU'
    LANGUAGE_EN = 'EN'
    LANGUAGE_KY = 'KY'
    LANGUAGE_CHOICES = [
        (LANGUAGE_RU, '🇷🇺 RU'),
        (LANGUAGE_EN, '🇺🇸 EN'),
        (LANGUAGE_KY, '🇰🇬 KY'),
    ]

    title = models.CharField(max_length=255, verbose_name="Название")
    slug = models.SlugField(unique=True, verbose_name="Слаг")
    genres = models.ManyToManyField(Genre, verbose_name="Жанры", blank=True)
    description = models.TextField(verbose_name="Описание", blank=True)
    poster = models.ImageField(upload_to='posters/', verbose_name="Постер", blank=True, null=True)
    poster_svg = models.CharField(
        max_length=100, blank=True, verbose_name="SVG постер (имя файла)",
        help_text="Например: poster1.svg — используется если нет загруженного постера"
    )
    duration_minutes = models.PositiveIntegerField(verbose_name="Длительность (мин)", default=120)
    age_rating = models.CharField(
        max_length=5, verbose_name="Возрастной рейтинг",
        choices=[('0+', '0+'), ('6+', '6+'), ('12+', '12+'), ('16+', '16+'), ('18+', '18+')],
        default='12+'
    )
    language = models.CharField(max_length=5, choices=LANGUAGE_CHOICES, default=LANGUAGE_RU, verbose_name="Язык")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=STATUS_NOW, verbose_name="Статус")
    release_date = models.DateField(verbose_name="Дата выхода", null=True, blank=True)
    is_3d = models.BooleanField(default=False, verbose_name="3D")
    is_vip = models.BooleanField(default=False, verbose_name="VIP")
    trailer_url = models.URLField(blank=True, verbose_name="Ссылка на трейлер")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    class Meta:
        verbose_name = "Фильм"
        verbose_name_plural = "Фильмы"
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    def get_duration_display_str(self):
        h = self.duration_minutes // 60
        m = self.duration_minutes % 60
        if h and m:
            return f"{h}ч {m}м"
        elif h:
            return f"{h}ч"
        return f"{m}м"

    def get_genres_str(self):
        return " / ".join([g.name for g in self.genres.all()])

    def get_poster_url(self):
        if self.poster:
            return self.poster.url
        if self.poster_svg:
            return f"/static/images/{self.poster_svg}"
        return "/static/images/poster1.svg"


class Hall(models.Model):
    HALL_TYPE_STANDARD = 'standard'
    HALL_TYPE_VIP = 'vip'
    HALL_TYPE_3D = '3d'
    HALL_TYPE_CHOICES = [
        (HALL_TYPE_STANDARD, 'Стандартный'),
        (HALL_TYPE_VIP, 'VIP'),
        (HALL_TYPE_3D, '3D'),
    ]

    number = models.PositiveIntegerField(verbose_name="Номер зала")
    name = models.CharField(max_length=100, verbose_name="Название зала")
    hall_type = models.CharField(max_length=20, choices=HALL_TYPE_CHOICES, default=HALL_TYPE_STANDARD, verbose_name="Тип")
    capacity = models.PositiveIntegerField(verbose_name="Вместимость", default=100)
    rows = models.PositiveIntegerField(verbose_name="Рядов", default=10)
    seats_per_row = models.PositiveIntegerField(verbose_name="Мест в ряду", default=10)
    description = models.TextField(verbose_name="Описание", blank=True)
    is_active = models.BooleanField(default=True, verbose_name="Активен")

    class Meta:
        verbose_name = "Зал"
        verbose_name_plural = "Залы"
        ordering = ['number']

    def __str__(self):
        return f"Зал {self.number} — {self.name}"


class Screening(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name='screenings', verbose_name="Фильм")
    hall = models.ForeignKey(Hall, on_delete=models.CASCADE, related_name='screenings', verbose_name="Зал")
    start_time = models.DateTimeField(verbose_name="Начало сеанса")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Цена (сом)")
    is_active = models.BooleanField(default=True, verbose_name="Активен")

    class Meta:
        verbose_name = "Сеанс"
        verbose_name_plural = "Сеансы"
        ordering = ['start_time']

    def __str__(self):
        local_time = self.start_time + timedelta(hours=6)
        return f"{self.film.title} — {local_time.strftime('%d.%m %H:%M')} — {self.hall}"

    def get_time_str(self):
        local_time = self.start_time + timedelta(hours=6)
        return local_time.strftime('%H:%M')

    def get_date_str(self):
        local_time = self.start_time + timedelta(hours=6)
        return local_time.strftime('%d.%m.%Y')


class Promotion(models.Model):
    BADGE_CHOICES = [
        ('🎉 Акция', '🎉 Акция'),
        ('👨‍👩‍👧 Семейный', '👨‍👩‍👧 Семейный'),
        ('🌙 Ночной', '🌙 Ночной'),
        ('🎓 Студентам', '🎓 Студентам'),
        ('🎂 Именинник', '🎂 Именинник'),
        ('💳 Скидка', '💳 Скидка'),
    ]

    title = models.CharField(max_length=200, verbose_name="Заголовок")
    badge = models.CharField(max_length=50, choices=BADGE_CHOICES, default='🎉 Акция', verbose_name="Бейдж")
    description = models.TextField(verbose_name="Описание")
    validity_text = models.CharField(max_length=200, verbose_name="Срок действия", blank=True,
                                     help_text="Например: 'До 31 декабря 2025' или 'Каждые выходные'")
    is_active = models.BooleanField(default=True, verbose_name="Активна")
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    class Meta:
        verbose_name = "Акция"
        verbose_name_plural = "Акции"
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class CinemaConfiguration(models.Model):
    name = models.CharField(max_length=200, default="Кинотеатр «Мир»", verbose_name="Название")
    address = models.CharField(max_length=300, default="ул. Токтогула 45, Манас", verbose_name="Адрес")
    phone = models.CharField(max_length=50, default="+996 312 123-456", verbose_name="Телефон")
    email = models.EmailField(default="info@kinomirkb.kg", verbose_name="Email")
    working_hours = models.CharField(max_length=100, default="Ежедневно 09:00–01:00", verbose_name="Режим работы")
    instagram_url = models.URLField(blank=True, verbose_name="Instagram")
    facebook_url = models.URLField(blank=True, verbose_name="Facebook")
    telegram_url = models.URLField(blank=True, verbose_name="Telegram")
    about_text = models.TextField(
        default="Современный кинотеатр в сердце Манаса. Три зала, VIP-зоны и лучшие премьеры мирового кино.",
        verbose_name="О кинотеатре (текст в подвале)"
    )
    stat_halls = models.CharField(max_length=20, default="3", verbose_name="Кол-во залов (статистика)")
    stat_seats = models.CharField(max_length=20, default="400+", verbose_name="Кол-во мест (статистика)")
    stat_films = models.CharField(max_length=20, default="15+", verbose_name="Кол-во фильмов (статистика)")
    stat_quality = models.CharField(max_length=20, default="IMAX", verbose_name="Качество (статистика)")

    class Meta:
        verbose_name = "Настройки кинотеатра"
        verbose_name_plural = "Настройки кинотеатра"

    def __str__(self):
        return self.name

    @classmethod
    def get_config(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class HeroSlide(models.Model):
    badge_text = models.CharField(max_length=200, default="🎬   Кино в сердце города", verbose_name="Текст бейджа")
    title = models.CharField(max_length=300, default="Твой мир большого кино", verbose_name="Заголовок")
    title_highlight = models.CharField(max_length=100, default="большого", verbose_name="Выделенное слово в заголовке",
                                       help_text="Это слово будет выделено красным цветом")
    subtitle = models.TextField(
        default="Три современных зала, VIP-сеансы, лучшие премьеры — всё это в кинотеатре «Мир» в самом центре Манаса.",
        verbose_name="Подзаголовок"
    )
    btn_primary_text = models.CharField(max_length=100, default="🎟 Купить билет", verbose_name="Кнопка (основная)")
    btn_secondary_text = models.CharField(max_length=100, default="📅 Расписание", verbose_name="Кнопка (вторичная)")
    is_active = models.BooleanField(default=True, verbose_name="Активен")

    class Meta:
        verbose_name = "Hero-секция"
        verbose_name_plural = "Hero-секция"

    def __str__(self):
        return f"Hero: {self.title}"