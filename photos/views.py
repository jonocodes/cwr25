import random

from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from .models import AuthQuestion, Keyphrase, Picture


def login_required_check(request):
    """Check if user is authenticated"""
    return request.session.get('authenticated', False)


def login(request):
    """Login page with trivia question"""
    if login_required_check(request):
        return redirect('home')
    
    # Get a random question or use the one from GET parameter
    question_id = request.GET.get('id')
    if question_id:
        question = get_object_or_404(AuthQuestion, id=question_id)
    else:
        questions = list(AuthQuestion.objects.all())
        if questions:
            question = random.choice(questions)
        else:
            # Create a default question if none exist
            question = AuthQuestion.objects.create(
                question="What is the passphrase?",
                answer1="w1nara1nb0w",
                answer2="secret"
            )
    
    # Check if answer was submitted
    answer = request.GET.get('answer', '')
    error = None
    if answer:
        if question.check_answer(answer):
            request.session['authenticated'] = True
            return redirect('home')
        else:
            error = "Incorrect answer. Please try again."
    
    # Get a few random photos for the slideshow
    photos = Picture.objects.filter(youtubeid__isnull=True).order_by('?')[:5]
    
    context = {
        'question': question,
        'question_text': question.question.replace('%%', '_____'),
        'error': error,
        'photos': photos
    }
    return render(request, 'photos/login.html', context)


def logout(request):
    """Logout"""
    request.session['authenticated'] = False
    return redirect('login')


def home(request):
    """Home page with search form"""
    if not login_required_check(request):
        return redirect('login')
    
    # Get filter options with counts
    years_with_counts = Picture.objects.exclude(campyear__isnull=True).values('campyear').annotate(
        count=Count('id')
    ).order_by('-campyear')
    
    sessions = Picture.objects.values_list('campsession', flat=True).exclude(campsession__isnull=True).distinct().order_by('campsession')
    
    # Get credits with photo counts
    credits_with_counts = Picture.objects.exclude(credit__isnull=True).values('credit').annotate(
        count=Count('id')
    ).order_by('credit')
    
    keyphrases = Keyphrase.objects.values_list('phrase', flat=True).distinct().order_by('phrase')
    
    # Get counts
    photo_count = Picture.objects.filter(youtubeid__isnull=True).count()
    video_count = Picture.objects.filter(youtubeid__isnull=False).count()
    no_keywords_count = Picture.objects.filter(keyphrases__isnull=True).count()
    
    # Random featured image
    featured = Picture.objects.filter(youtubeid__isnull=True).order_by('?').first()
    
    context = {
        'years_with_counts': years_with_counts,
        'sessions': sessions,
        'credits_with_counts': credits_with_counts,
        'keyphrases': keyphrases,
        'photo_count': photo_count,
        'video_count': video_count,
        'no_keywords_count': no_keywords_count,
        'featured': featured,
    }
    return render(request, 'photos/home.html', context)


def search(request):
    """Search results page with infinite scroll support"""
    if not login_required_check(request):
        return redirect('login')
    
    # Get search parameters
    year = request.GET.get('campyear', '')
    session = request.GET.get('campsession', '')
    credit = request.GET.get('credit', '')
    keyphrase = request.GET.get('keyphrase', '')
    no_keywords = request.GET.get('no_keywords', '')
    media = request.GET.get('media', 'both')
    page = request.GET.get('page', 1)
    
    # Build query
    pictures = Picture.objects.all()
    
    if year:
        if year == 'unknown':
            pictures = pictures.filter(campyear__isnull=True)
        else:
            pictures = pictures.filter(campyear=year)
    
    if session:
        if session == 'unknown':
            pictures = pictures.filter(campsession__isnull=True)
        else:
            pictures = pictures.filter(campsession=session)
    
    if credit:
        if credit == 'unknown':
            pictures = pictures.filter(credit__isnull=True)
        else:
            pictures = pictures.filter(credit=credit)
    
    if no_keywords:
        # Filter for pictures with no keyphrases
        pictures = pictures.filter(keyphrases__isnull=True)
    elif keyphrase:
        pictures = pictures.filter(keyphrases__phrase=keyphrase).distinct()
    
    if media == 'photos':
        pictures = pictures.filter(youtubeid__isnull=True)
    elif media == 'videos':
        pictures = pictures.filter(youtubeid__isnull=False)

    pictures = pictures.order_by('campyear')
    
    # Store search in session for navigation
    request.session['last_search'] = request.GET.urlencode()
    request.session['search_results'] = list(pictures.values_list('id', flat=True))
    
    # Paginate - 24 per page for nice grid
    paginator = Paginator(pictures, 24)
    page_obj = paginator.get_page(page)
    
    context = {
        'page_obj': page_obj,
        'total_count': paginator.count,
        'search_params': request.GET,
    }
    
    # If HTMX request (infinite scroll), return only the grid items
    if request.htmx:
        return render(request, 'photos/partials/photo_grid.html', context)
    
    return render(request, 'photos/search.html', context)


def picture_detail(request, picture_id):
    """Picture detail page"""
    if not login_required_check(request):
        return redirect('login')
    
    picture = get_object_or_404(Picture, id=picture_id)
    
    # Get navigation (previous/next from search results)
    search_results = request.session.get('search_results', [])
    current_index = None
    prev_picture = None
    next_picture = None
    
    if picture.id in search_results:
        current_index = search_results.index(picture.id)
        if current_index > 0:
            prev_picture = Picture.objects.get(id=search_results[current_index - 1])
        if current_index < len(search_results) - 1:
            next_picture = Picture.objects.get(id=search_results[current_index + 1])
    
    # Get keyphrases
    keyphrases = picture.keyphrases.all()
    
    context = {
        'picture': picture,
        'keyphrases': keyphrases,
        'prev_picture': prev_picture,
        'next_picture': next_picture,
        'current_index': current_index + 1 if current_index is not None else None,
        'total_results': len(search_results) if search_results else None,
        'search_url': '/search/?' + request.session.get('last_search', ''),
    }
    return render(request, 'photos/picture_detail.html', context)


def add_keyphrase(request, picture_id):
    """Add a keyphrase via HTMX"""
    if not login_required_check(request):
        return redirect('login')
    
    picture = get_object_or_404(Picture, id=picture_id)
    
    if request.method == 'POST':
        phrase = request.POST.get('phrase', '').strip()
        if phrase:
            # Check if it already exists
            if not picture.keyphrases.filter(phrase=phrase).exists():
                Keyphrase.objects.create(picture=picture, phrase=phrase)
    
    # Return updated keyphrase list
    keyphrases = picture.keyphrases.all()
    return render(request, 'photos/partials/keyphrase_list.html', {
        'picture': picture,
        'keyphrases': keyphrases
    })


def remove_keyphrase(request, picture_id, keyphrase_id):
    """Remove a keyphrase via HTMX"""
    if not login_required_check(request):
        return redirect('login')
    
    picture = get_object_or_404(Picture, id=picture_id)
    keyphrase = get_object_or_404(Keyphrase, id=keyphrase_id, picture=picture)
    
    if request.method == 'POST':
        keyphrase.delete()
    
    # Return updated keyphrase list
    keyphrases = picture.keyphrases.all()
    return render(request, 'photos/partials/keyphrase_list.html', {
        'picture': picture,
        'keyphrases': keyphrases
    })
