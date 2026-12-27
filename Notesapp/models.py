from django.db import models
from django.contrib.auth.models import User   # ✅ ADD

class Notes(models.Model):
    STATUS = (
        ("new", "NEWEST"),
        ("old", "OLDEST"),
        ("title", "TITLE"),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)  # ✅ IMPORTANT

    heading = models.CharField(max_length=200)
    text = models.TextField()
    time = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, choices=STATUS, default="old")

    def __str__(self):
        return self.heading