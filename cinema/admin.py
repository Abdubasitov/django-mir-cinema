from datetime import timedelta

from django.contrib import admin
from django.utils.html import format_html
from django.utils import timezone
from unfold.admin import ModelAdmin, TabularInline, StackedInline
from unfold.decorators import display
from .models import Film, Genre, Hall, Screening, Promotion, CinemaConfiguration, HeroSlide


@admin.register(Genre)
class GenreAdmin(ModelAdmin):
    list_display = ['name', 'slug']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}


class ScreeningInline(TabularInline):
    model = Screening
    extra = 3
    max_num = 50
    fields = ['hall', 'start_time', 'price', 'is_active']
    verbose_name = "Сеанс"
    verbose_name_plural = "Сеансы (кнопка «Добавить ещё» внизу)"
    ordering = ['start_time']
    show_change_link = True

    def get_queryset(self, request):
        """Скрывать сеансы, время которых уже прошло"""
        qs = super().get_queryset(request)
        return qs.filter(start_time__gte=timezone.now())


@admin.register(Film)
class FilmAdmin(ModelAdmin):
    list_display = ['poster_preview', 'title', 'genres_list', 'duration_display',
                    'age_rating', 'status_badge', 'screenings_count', 'is_3d', 'is_vip', 'order']
    list_display_links = ['title']
    list_filter = ['status', 'is_3d', 'is_vip', 'language', 'genres']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['order']
    inlines = [ScreeningInline]

    fieldsets = (
        ("Основная информация", {
            "fields": ("title", "slug", "genres", "description"),
        }),
        ("Постер", {
            "fields": ("poster", "poster_svg"),
            "description": "Загрузите постер или укажите имя SVG-файла из /static/images/"
        }),
        ("Параметры", {
            "fields": ("duration_minutes", "age_rating", "language", "status", "release_date"),
        }),
        ("Особенности", {
            "fields": ("is_3d", "is_vip", "trailer_url", "order"),
        }),
    )

    @display(description="Постер")
    def poster_preview(self, obj):
        url = obj.get_poster_url()
        return format_html(
            '<img src="{}" style="width:40px;height:56px;object-fit:cover;border-radius:4px;">',
            url
        )

    @display(description="Жанры")
    def genres_list(self, obj):
        return obj.get_genres_str() or "—"

    @display(description="Длит.")
    def duration_display(self, obj):
        return obj.get_duration_display_str()

    @display(description="Сеансов")
    def screenings_count(self, obj):
        count = obj.screenings.filter(is_active=True, start_time__gte=timezone.now()).count()
        if count:
            return format_html(
                '<span style="background:rgba(220,38,38,0.15);color:#dc2626;'
                'padding:2px 8px;border-radius:12px;font-size:0.8rem;">{}</span>',
                count
            )
        return "—"

    @display(description="Статус", label={
        'now': 'success',
        'soon': 'warning',
        'archive': 'danger',
    })
    def status_badge(self, obj):
        return obj.get_status_display()


@admin.register(Hall)
class HallAdmin(ModelAdmin):
    list_display = ['number', 'name', 'hall_type', 'capacity', 'rows', 'seats_per_row', 'is_active']
    list_editable = ['is_active']
    list_filter = ['hall_type', 'is_active']

    fieldsets = (
        ("Основная информация", {
            "fields": ("number", "name", "hall_type", "is_active"),
        }),
        ("Параметры", {
            "fields": ("capacity", "rows", "seats_per_row", "description"),
        }),
    )


@admin.register(Screening)
class ScreeningAdmin(ModelAdmin):
    list_display = ['film_title', 'hall_name', 'date_display', 'time_display', 'price', 'is_active']
    list_filter = ['is_active', 'hall', 'film']
    search_fields = ['film__title']
    list_editable = ['price', 'is_active']
    date_hierarchy = 'start_time'

    fieldsets = (
        ("Сеанс", {
            "fields": ("film", "hall", "start_time", "price", "is_active"),
        }),
    )

    def get_queryset(self, request):
        """Показывать только будущие сеансы"""
        qs = super().get_queryset(request)
        return qs.filter(start_time__gte=timezone.now())

    @display(description="Фильм")
    def film_title(self, obj):
        return obj.film.title

    @display(description="Зал")
    def hall_name(self, obj):
        return str(obj.hall)

    @display(description="Дата")
    def date_display(self, obj):
        return obj.start_time.strftime('%d.%m.%Y')

    @display(description="Время")
    def time_display(self, obj):
        return obj.start_time.strftime('%H:%M')


@admin.register(Promotion)
class PromotionAdmin(ModelAdmin):
    list_display = ['badge', 'title', 'validity_text', 'is_active', 'order']
    list_editable = ['is_active', 'order']
    list_filter = ['is_active']
    search_fields = ['title', 'description']

    fieldsets = (
        ("Акция", {
            "fields": ("title", "badge", "description", "validity_text"),
        }),
        ("Настройки", {
            "fields": ("is_active", "order"),
        }),
    )


@admin.register(CinemaConfiguration)
class CinemaConfigurationAdmin(ModelAdmin):
    fieldsets = (
        ("Контактная информация", {
            "fields": ("name", "address", "phone", "email", "working_hours"),
        }),
        ("Социальные сети", {
            "fields": ("instagram_url", "facebook_url", "telegram_url"),
        }),
        ("Текст о кинотеатре", {
            "fields": ("about_text",),
        }),
        ("Статистика на главной", {
            "fields": ("stat_halls", "stat_seats", "stat_films", "stat_quality"),
        }),
    )

    def has_add_permission(self, request):
        return not CinemaConfiguration.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(HeroSlide)
class HeroSlideAdmin(ModelAdmin):
    list_display = ['title', 'badge_text', 'is_active']
    list_editable = ['is_active']

    fieldsets = (
        ("Контент", {
            "fields": ("badge_text", "title", "title_highlight", "subtitle"),
        }),
        ("Кнопки", {
            "fields": ("btn_primary_text", "btn_secondary_text"),
        }),
        ("Настройки", {
            "fields": ("is_active",),
        }),
    )

    def has_add_permission(self, request):
        return not HeroSlide.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


# Helper function for badge count
def film_count(request):
    count = Film.objects.filter(status='now').count()
    return str(count) if count else None