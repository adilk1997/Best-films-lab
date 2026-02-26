from django.shortcuts import render, redirect
from .models import Film
from .forms import ReviewForm
from django.views.generic.edit import CreateView

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')



def film_index(request):
    films = Film.objects.all()
    return render(request, 'films/index.html', {'films': films})

def film_detail(request, film_id):
    film = Film.objects.get(id=film_id)
    review_form = ReviewForm()
    return render(request, 'films/detail.html', {
        'film': film,
        'review_form': review_form
    })

def add_review(request, film_id):
    form = ReviewForm(request.POST)
    if form.is_valid():
        new_review = form.save(commit=False)
        new_review.film_id = film_id
        new_review.save()
    return redirect('film-detail', film_id=film_id)

class FilmCreate(CreateView):
    model = Film
    fields = '__all__'