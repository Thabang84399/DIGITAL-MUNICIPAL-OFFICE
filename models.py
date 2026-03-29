from django.db import models
from django.conf import settings

class MeterReading(models.Model):
    """Model for water meter readings"""
    STATUS_CHOICES = (
        ('pending', 'Pending Verification'),
        ('verified', 'Verified'),
        ('rejected', 'Rejected'),
    )
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    reading_value = models.IntegerField()
    reading_date = models.DateTimeField(auto_now_add=True)
    photo = models.ImageField(upload_to='meter_readings/', blank=True, null=True)
    gps_latitude = models.DecimalField(max_digits=10, decimal_places=6, blank=True, null=True)
    gps_longitude = models.DecimalField(max_digits=10, decimal_places=6, blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    previous_reading = models.IntegerField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.reading_value} ({self.reading_date})"


class ServiceRequest(models.Model):
    """Model for service delivery requests"""
    CATEGORY_CHOICES = (
        ('water', 'Water Leak'),
        ('electricity', 'Electricity Fault'),
        ('roads', 'Pothole'),
        ('waste', 'Waste Collection'),
        ('other', 'Other'),
    )
    
    STATUS_CHOICES = (
        ('reported', 'Reported'),
        ('assigned', 'Assigned to Department'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('confirmed', 'Confirmed by User'),
    )
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    request_id = models.CharField(max_length=20, unique=True, editable=False)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField()
    photo = models.ImageField(upload_to='service_requests/', blank=True, null=True)
    location_address = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='reported')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if not self.request_id:
            # Generate unique ID: SR-YYYY-XXXXX
            import datetime
            year = datetime.datetime.now().year
            last_request = ServiceRequest.objects.all().order_by('id').last()
            if last_request:
                last_num = int(last_request.request_id.split('-')[-1])
                new_num = last_num + 1
            else:
                new_num = 1
            self.request_id = f"SR-{year}-{new_num:05d}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.request_id} - {self.get_category_display()} ({self.status})"

