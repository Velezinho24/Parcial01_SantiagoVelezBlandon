from django.shortcuts import render, redirect
from django.views.generic import TemplateView
from .forms import FlightForm

# Create your views here.

class HomePageView(TemplateView):
    template_name = "home.html"

def flight_register(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home') 
    else:
        form = FlightForm()
    
    return render(request, 'registration.html', {'form': form})