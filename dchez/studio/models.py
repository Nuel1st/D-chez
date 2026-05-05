from django.db import models

class Client(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, unique=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Measurement(models.Model):
    client = models.OneToOneField(Client, on_delete=models.CASCADE)

    chest = models.FloatField()
    waist = models.FloatField()
    hip = models.FloatField()
    shoulder = models.FloatField()
    length = models.FloatField()

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.client.name} Measurements"


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('cutting', 'Cutting'),
        ('sewing', 'Sewing'),
        ('fitting', 'Fitting'),
        ('completed', 'Completed'),
    ]

    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    style_name = models.CharField(max_length=100)
    description = models.TextField()

    reference_image = models.ImageField(upload_to='orders/', blank=True, null=True)

    price = models.DecimalField(max_digits=10, decimal_places=2)
    deadline = models.DateField()

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.style_name} - {self.client.name}"