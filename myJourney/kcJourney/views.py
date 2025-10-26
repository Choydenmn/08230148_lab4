from django.shortcuts import render
from .models import LearningJourney, AboutMe

def index(request):
    journeys = LearningJourney.objects.all()
    return render(request, 'kcJourney/index.html', {'journeys': journeys})

def about_me(request):
    about = AboutMe.objects.first()
    return render(request, 'kcJourney/aboutMe.html', {'about': about})