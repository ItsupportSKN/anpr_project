from django.db import models

class PlateLog(models.Model):
    plate_number = models.CharField(max_length=20)
    image = models.ImageField(upload_to='plates/')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.plate_number} - {self.timestamp}"