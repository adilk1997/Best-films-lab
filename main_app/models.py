from django.db import models
from django.urls import reverse

RATINGS = (
    ('1', '1 - Terrible'),
    ('2', '2 - Bad'),
    ('3', '3 - Ok'),
    ('4', '4 - Great'),
    ('5', '5 - Masterpiece'),
)

class Film(models.Model):
    title = models.CharField(max_length=100)
    director = models.CharField(max_length=100)
    description = models.TextField(max_length=250)
    year = models.IntegerField()
    rating = models.IntegerField()

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('film-detail', kwargs={'film_id': self.id})
    
class Review(models.Model):
    date = models.DateField('Review date')
    score = models.CharField(
        max_length=1,
        choices=RATINGS,
        default=RATINGS[2][0]
    )
    comment = models.TextField(max_length=250, blank=True)

    film = models.ForeignKey(Film, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.get_score_display()} on {self.date}"

    class Meta:
        ordering = ['-date']