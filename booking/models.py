from django.db import models
from django.contrib.auth.models import User



class Service(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField()

    price = models.DecimalField(max_digits=10, decimal_places=2)

    duration = models.PositiveIntegerField()

    image = models.ImageField(upload_to='services/', blank=True, null=True)

    def __str__(self):
        return self.name

class Booking(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    name = models.CharField(max_length=100)

    phone = models.CharField(max_length=15)

    service = models.ForeignKey(Service, on_delete=models.CASCADE)

    date = models.DateField()

    time = models.TimeField()

    message = models.TextField(blank=True)

    def __str__(self):
        return self.name