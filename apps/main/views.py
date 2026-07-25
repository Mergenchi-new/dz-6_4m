from django.shortcuts import render
from apps.main.models import Site_settings

def home(request):
    site_settings = Site_settings.objects.first()
    return render(request, 'index.html', {'site_settings': site_settings})