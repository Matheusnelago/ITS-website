from django.db import models

# Create your models here.


class DriverLogin(models.Model):
    plate_no = models.CharField(max_length=20)
    licence_no = models.CharField(max_length=20)

    def __str__(self):
        return self.plate_no

class CentralViolationsDatabase(models.Model):
    plate_no = models.CharField(max_length=20)
    location = models.Choices(
        'New York',
        'Los Angeles',
        'Chicago',
        'Houston',
        'Phoenix')
    violation_type = models.Choices(
        'Speeding',
        'Illegal Parking',
        'Red Light Violation',
        'DUI',)
    violation_date = models.DateField()
    fine_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.Choices(
        'Paid',
        'Unpaid',
        'Contested')

    def __str__(self):
        return self.plate_no
