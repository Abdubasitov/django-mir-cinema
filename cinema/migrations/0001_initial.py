from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Genre',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, verbose_name='Название')),
                ('slug', models.SlugField(unique=True, verbose_name='Слаг')),
            ],
            options={
                'verbose_name': 'Жанр',
                'verbose_name_plural': 'Жанры',
                'ordering': ['name'],
            },
        ),
        migrations.CreateModel(
            name='Hall',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('number', models.PositiveIntegerField(verbose_name='Номер зала')),
                ('name', models.CharField(max_length=100, verbose_name='Название зала')),
                ('hall_type', models.CharField(choices=[('standard', 'Стандартный'), ('vip', 'VIP'), ('3d', '3D')], default='standard', max_length=20, verbose_name='Тип')),
                ('capacity', models.PositiveIntegerField(default=100, verbose_name='Вместимость')),
                ('rows', models.PositiveIntegerField(default=10, verbose_name='Рядов')),
                ('seats_per_row', models.PositiveIntegerField(default=10, verbose_name='Мест в ряду')),
                ('description', models.TextField(blank=True, verbose_name='Описание')),
                ('is_active', models.BooleanField(default=True, verbose_name='Активен')),
            ],
            options={
                'verbose_name': 'Зал',
                'verbose_name_plural': 'Залы',
                'ordering': ['number'],
            },
        ),
        migrations.CreateModel(
            name='CinemaConfiguration',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(default='Кинотеатр «Мир»', max_length=200, verbose_name='Название')),
                ('address', models.CharField(default='ул. Токтогула 45, Манас', max_length=300, verbose_name='Адрес')),
                ('phone', models.CharField(default='+996 312 123-456', max_length=50, verbose_name='Телефон')),
                ('email', models.EmailField(default='info@kinomirkb.kg', verbose_name='Email')),
                ('working_hours', models.CharField(default='Ежедневно 09:00–01:00', max_length=100, verbose_name='Режим работы')),
                ('instagram_url', models.URLField(blank=True, verbose_name='Instagram')),
                ('facebook_url', models.URLField(blank=True, verbose_name='Facebook')),
                ('telegram_url', models.URLField(blank=True, verbose_name='Telegram')),
                ('about_text', models.TextField(default='Современный кинотеатр в сердце Манаса.', verbose_name='О кинотеатре (текст в подвале)')),
                ('stat_halls', models.CharField(default='3', max_length=20, verbose_name='Кол-во залов (статистика)')),
                ('stat_seats', models.CharField(default='400+', max_length=20, verbose_name='Кол-во мест (статистика)')),
                ('stat_films', models.CharField(default='15+', max_length=20, verbose_name='Кол-во фильмов (статистика)')),
                ('stat_quality', models.CharField(default='IMAX', max_length=20, verbose_name='Качество (статистика)')),
            ],
            options={
                'verbose_name': 'Настройки кинотеатра',
                'verbose_name_plural': 'Настройки кинотеатра',
            },
        ),
        migrations.CreateModel(
            name='HeroSlide',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('badge_text', models.CharField(default='🎬   Кино в сердце города', max_length=200, verbose_name='Текст бейджа')),
                ('title', models.CharField(default='Твой мир большого кино', max_length=300, verbose_name='Заголовок')),
                ('title_highlight', models.CharField(default='большого', help_text='Это слово будет выделено красным цветом', max_length=100, verbose_name='Выделенное слово в заголовке')),
                ('subtitle', models.TextField(default='Три современных зала, VIP-сеансы, лучшие премьеры.', verbose_name='Подзаголовок')),
                ('btn_primary_text', models.CharField(default='🎟 Купить билет', max_length=100, verbose_name='Кнопка (основная)')),
                ('btn_secondary_text', models.CharField(default='📅 Расписание', max_length=100, verbose_name='Кнопка (вторичная)')),
                ('is_active', models.BooleanField(default=True, verbose_name='Активен')),
            ],
            options={
                'verbose_name': 'Hero-секция',
                'verbose_name_plural': 'Hero-секция',
            },
        ),
        migrations.CreateModel(
            name='Film',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=255, verbose_name='Название')),
                ('slug', models.SlugField(unique=True, verbose_name='Слаг')),
                ('description', models.TextField(blank=True, verbose_name='Описание')),
                ('poster', models.ImageField(blank=True, null=True, upload_to='posters/', verbose_name='Постер')),
                ('poster_svg', models.CharField(blank=True, help_text='Например: poster1.svg', max_length=100, verbose_name='SVG постер (имя файла)')),
                ('duration_minutes', models.PositiveIntegerField(default=120, verbose_name='Длительность (мин)')),
                ('age_rating', models.CharField(choices=[('0+', '0+'), ('6+', '6+'), ('12+', '12+'), ('16+', '16+'), ('18+', '18+')], default='12+', max_length=5, verbose_name='Возрастной рейтинг')),
                ('language', models.CharField(choices=[('RU', '🇷🇺 RU'), ('EN', '🇺🇸 EN'), ('KY', '🇰🇬 KY')], default='RU', max_length=5, verbose_name='Язык')),
                ('status', models.CharField(choices=[('now', 'В прокате'), ('soon', 'Скоро'), ('archive', 'Архив')], default='now', max_length=10, verbose_name='Статус')),
                ('release_date', models.DateField(blank=True, null=True, verbose_name='Дата выхода')),
                ('is_3d', models.BooleanField(default=False, verbose_name='3D')),
                ('is_vip', models.BooleanField(default=False, verbose_name='VIP')),
                ('trailer_url', models.URLField(blank=True, verbose_name='Ссылка на трейлер')),
                ('order', models.PositiveIntegerField(default=0, verbose_name='Порядок')),
                ('genres', models.ManyToManyField(blank=True, to='cinema.genre', verbose_name='Жанры')),
            ],
            options={
                'verbose_name': 'Фильм',
                'verbose_name_plural': 'Фильмы',
                'ordering': ['order', 'title'],
            },
        ),
        migrations.CreateModel(
            name='Screening',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('start_time', models.DateTimeField(verbose_name='Начало сеанса')),
                ('price', models.DecimalField(decimal_places=2, max_digits=8, verbose_name='Цена (сом)')),
                ('is_active', models.BooleanField(default=True, verbose_name='Активен')),
                ('film', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='screenings', to='cinema.film', verbose_name='Фильм')),
                ('hall', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='screenings', to='cinema.hall', verbose_name='Зал')),
            ],
            options={
                'verbose_name': 'Сеанс',
                'verbose_name_plural': 'Сеансы',
                'ordering': ['start_time'],
            },
        ),
        migrations.CreateModel(
            name='Promotion',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200, verbose_name='Заголовок')),
                ('badge', models.CharField(choices=[('🎉 Акция', '🎉 Акция'), ('👨\u200d👩\u200d👧 Семейный', '👨\u200d👩\u200d👧 Семейный'), ('🌙 Ночной', '🌙 Ночной'), ('🎓 Студентам', '🎓 Студентам'), ('🎂 Именинник', '🎂 Именинник'), ('💳 Скидка', '💳 Скидка')], default='🎉 Акция', max_length=50, verbose_name='Бейдж')),
                ('description', models.TextField(verbose_name='Описание')),
                ('validity_text', models.CharField(blank=True, help_text="Например: 'До 31 декабря 2025'", max_length=200, verbose_name='Срок действия')),
                ('is_active', models.BooleanField(default=True, verbose_name='Активна')),
                ('order', models.PositiveIntegerField(default=0, verbose_name='Порядок')),
            ],
            options={
                'verbose_name': 'Акция',
                'verbose_name_plural': 'Акции',
                'ordering': ['order', 'title'],
            },
        ),
    ]
