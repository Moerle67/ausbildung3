from django.db import models
from django.urls import reverse

from stammdaten.models import Gruppe
from stammdaten.models import Ausbilder as Aubi

# Create your models here.

class Daytime(models.Model):
    short = models.CharField(("Kürzel"), max_length=2)
    description = models.CharField(("Beschreibung"), max_length=50)

    class Meta:
        verbose_name = ("Tageszeit")
        verbose_name_plural = ("Tageszeiten")

    def __str__(self):
        return f"{self.short}/{self.description}"

    def get_absolute_url(self):
        return reverse("Daytime_detail", kwargs={"pk": self.pk})
    
class Block(models.Model):
    DAYTIME_CHOICES = (
    #    ("gt", "Ganztag"),
        ("am", "Vormittag"),
        ("pm", "Nachmittag"),
    )
    group = models.ForeignKey(Gruppe, verbose_name=("Gruppe"), on_delete=models.CASCADE)
    year = models.IntegerField(("Jahr"))
    kw = models.IntegerField(("Kalenderwoche"))
    day = models.IntegerField(("Tag"))
    daytime = models.CharField(("Tageszeit"), max_length=2, choices=DAYTIME_CHOICES)
    teacher = models.ForeignKey(Aubi, verbose_name=("Ausbilder"), on_delete=models.CASCADE, null=True, blank=True)
    content = models.CharField(("Info"), max_length=50, null=True, blank=True)
    # lehrblock = models.ForeignKey(Lehrblock, verbose_name=("Ausbildungseinheit"), on_delete=models.CASCADE, null=True, blank=True)

    class Meta:
        verbose_name = ("Block")
        verbose_name_plural = ("Blöcke")
        ordering = ["group", "year","kw", "day", "daytime"]

    def __str__(self):
        return f"{self.group.short} - {self.year}/{self.kw}/{self.day}/{self.get_daytime_display()} - {'' if self.teacher is None else self.teacher.user.last_name}"

    def get_absolute_url(self):
        return reverse("Block_detail", kwargs={"pk": self.pk})

