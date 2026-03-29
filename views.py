from django.shortcuts import render, redirect
from django.contrib import messages
from .models import MeterReading, ServiceRequest
from .forms import MeterReadingForm, ServiceRequestForm

def home(request):
    """Home page view - displays account summary and recent activity"""
    context = {}
    
    if request.user.is_authenticated:
        # Get user's recent meter readings
        recent_readings = MeterReading.objects.filter(user=request.user).order_by('-reading_date')[:3]
        
        # Get user's open service requests
        open_requests = ServiceRequest.objects.filter(
            user=request.user
        ).exclude(status='confirmed').order_by('-created_at')[:3]
        
        context = {
            'recent_readings': recent_readings,
            'open_requests': open_requests,
        }
    
    return render(request, 'reports/home.html', context)


def submit_reading(request):
    """Meter reading submission view"""
    # Get previous reading (used in both POST and GET)
    previous_reading = None
    if request.user.is_authenticated:
        previous_reading = MeterReading.objects.filter(
            user=request.user
        ).order_by('-reading_date').first()
    
    if request.method == 'POST':
        form = MeterReadingForm(request.POST, request.FILES)
        if form.is_valid():
            reading = form.save(commit=False)
            if request.user.is_authenticated:
                reading.user = request.user
            else:
                reading.user_id = 1  # Demo user
            if previous_reading:
                reading.previous_reading = previous_reading.reading_value
            reading.save()
            messages.success(request, 'Your meter reading has been submitted successfully!')
            return redirect('home')
    else:
        form = MeterReadingForm()
    
    context = {
        'form': form,
        'previous_reading': previous_reading.reading_value if previous_reading else None,
    }
    return render(request, 'reports/submit_reading.html', context)


def request_list(request):
    """Service request list view"""
    requests = ServiceRequest.objects.all().order_by('-created_at')[:10]  # Demo all
    context = {'requests': requests}
    return render(request, 'reports/request_list.html', context)


def request_detail(request, request_id):
    """Service request detail view"""
    service_request = ServiceRequest.objects.get(request_id=request_id)
    context = {'request': service_request}
    return render(request, 'reports/request_detail.html', context)


def new_request(request):
    """Create new service request"""
    if request.method == 'POST':
        form = ServiceRequestForm(request.POST, request.FILES)
        if form.is_valid():
            service_request = form.save(commit=False)
            if request.user.is_authenticated:
                service_request.user = request.user
            else:
                service_request.user_id = 1  # Demo user
            service_request.save()
            messages.success(request, f'Your request {service_request.request_id} has been submitted!')
            return redirect('request_list')
    else:
        form = ServiceRequestForm()
    
    context = {'form': form}
    return render(request, 'reports/new_request.html', context)

