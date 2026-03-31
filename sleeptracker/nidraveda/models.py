from django.db import models

class SleepEntry(models.Model):
    sleep_time = models.TimeField()
    wake_time = models.TimeField()
    quality = models.CharField(max_length=20)
    disturbance = models.CharField(max_length=10)
    dosha = models.CharField(max_length=20)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.dosha
