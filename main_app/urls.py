from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('films/', views.film_index, name='film-index'),
    path('films/<int:film_id>/', views.film_detail, name='film-detail'),
    path('films/<int:film_id>/add-review/', views.add_review, name='add-review'),
    path('films/create/', views.FilmCreate.as_view(), name='film-create'),
]