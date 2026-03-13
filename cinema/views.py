import datetime

from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import Film, Screening, Promotion, CinemaConfiguration, HeroSlide, Hall, Genre


def get_context():
    """Common context for all pages"""
    config = CinemaConfiguration.get_config()
    return {'config': config}


def index(request):
    config = CinemaConfiguration.get_config()
    hero = HeroSlide.objects.filter(is_active=True).first()

    now = timezone.now()
    today = now.date()

    today_screenings = Screening.objects.filter(
        start_time__date=today,
        start_time__gte=now,  # только будущие сеансы
        is_active=True
    ).select_related('film', 'hall').order_by('start_time')

    # Group screenings by film
    films_today = {}
    for screening in today_screenings:
        fid = screening.film_id
        if fid not in films_today:
            films_today[fid] = {
                'film': screening.film,
                'screenings': []
            }
        films_today[fid]['screenings'].append(screening)

    films_now = Film.objects.filter(status='now').prefetch_related('genres').order_by('order')[:4]
    films_soon = Film.objects.filter(status='soon').prefetch_related('genres').order_by('order')[:4]
    promotions = Promotion.objects.filter(is_active=True).order_by('order')[:3]

    return render(request, 'cinema/index.html', {
        'config': config,
        'hero': hero,
        'films_today': list(films_today.values()),
        'films_now': films_now,
        'films_soon': films_soon,
        'promotions': promotions,
    })


def afisha(request):
    config = CinemaConfiguration.get_config()
    status_filter = request.GET.get('status', 'all')
    genre_filter = request.GET.get('genre', '')

    films = Film.objects.exclude(status='archive').prefetch_related('genres').order_by('order')

    if status_filter == 'now':
        films = films.filter(status='now')
    elif status_filter == 'soon':
        films = films.filter(status='soon')

    if genre_filter:
        films = films.filter(genres__slug=genre_filter)

    genres = Genre.objects.all()

    return render(request, 'cinema/afisha.html', {
        'config': config,
        'films': films,
        'genres': genres,
        'status_filter': status_filter,
        'genre_filter': genre_filter,
    })


def film_detail(request, slug):
    config = CinemaConfiguration.get_config()
    film = get_object_or_404(Film, slug=slug)

    now = timezone.now()

    screenings = Screening.objects.filter(
        film=film,
        start_time__gte=now,  # только будущие сеансы
        is_active=True
    ).select_related('hall').order_by('start_time')

    # Group by date
    screenings_by_date = {}
    for s in screenings:
        d = s.start_time.date()
        if d not in screenings_by_date:
            screenings_by_date[d] = []
        screenings_by_date[d].append(s)

    return render(request, 'cinema/film.html', {
        'config': config,
        'film': film,
        'screenings_by_date': screenings_by_date,
    })


def schedule(request):
    config = CinemaConfiguration.get_config()
    now = timezone.now()
    today = now.date()
    selected_date_str = request.GET.get('date', today.strftime('%Y-%m-%d'))

    try:
        y, m, d = selected_date_str.split('-')
        selected_date = datetime.date(int(y), int(m), int(d))
    except Exception:
        selected_date = today

    date_range = [today + datetime.timedelta(days=i) for i in range(7)]

    if selected_date == today:
        # Сегодня — скрывать прошедшие сеансы
        screenings = Screening.objects.filter(
            start_time__date=selected_date,
            start_time__gte=now,
            is_active=True
        ).select_related('film', 'hall').order_by('start_time')
    else:
        # Другие дни — показывать все
        screenings = Screening.objects.filter(
            start_time__date=selected_date,
            is_active=True
        ).select_related('film', 'hall').order_by('start_time')

    # Group by film
    films_schedule = {}
    for s in screenings:
        fid = s.film_id
        if fid not in films_schedule:
            films_schedule[fid] = {'film': s.film, 'screenings': []}
        films_schedule[fid]['screenings'].append(s)

    return render(request, 'cinema/schedule.html', {
        'config': config,
        'date_range': date_range,
        'selected_date': selected_date,
        'films_schedule': list(films_schedule.values()),
        'today': today,
    })


def promo(request):
    config = CinemaConfiguration.get_config()
    promotions = Promotion.objects.filter(is_active=True).order_by('order')
    return render(request, 'cinema/promo.html', {
        'config': config,
        'promotions': promotions,
    })

def contacts(request):
    config = CinemaConfiguration.get_config()
    halls = Hall.objects.filter(is_active=True).order_by('number')
    hero = HeroSlide.objects.filter(is_active=True).first()

    hero_title_before = ''
    hero_title_after = ''
    if hero and hero.title_highlight and hero.title_highlight in hero.title:
        parts = hero.title.split(hero.title_highlight, 1)
        hero_title_before = parts[0]
        hero_title_after = parts[1]

    return render(request, 'cinema/contacts.html', {
        'config': config,
        'halls': halls,
        'hero': hero,
        'hero_title_before': hero_title_before,
        'hero_title_after': hero_title_after,
    })

def seats(request):
    config = CinemaConfiguration.get_config()
    screening_id = request.GET.get('screening')
    screening = None
    if screening_id:
        screening = Screening.objects.filter(pk=screening_id).select_related('film', 'hall').first()
    return render(request, 'cinema/seats.html', {
        'config': config,
        'screening': screening,
    })


def film_count(request):
    """Used in sidebar badge"""
    return str(Film.objects.filter(status='now').count())