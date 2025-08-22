from django.db import models

# Create your models here.

class Flight(models.Model):
    flight_type = [
        ('NAC', 'Nacional'),
        ('INT', 'Internacional'),
    ]

    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    type = models.CharField(max_length=3, choices=flight_type, default='NAC')
    price = models.DecimalField(max_digits=20, decimal_places=2)

    def __str__(self):
        return f"{self.name} ({self.get_type_display()}) - ${self.price}"