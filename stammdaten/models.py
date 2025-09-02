from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


# Create your models here.

class Ausbilder(models.Model):
    user = models.OneToOneField(User, verbose_name=("User"), on_delete=models.CASCADE, related_name="User2", null=True, blank=True)
    kuerzel = models.CharField(("Kürzel"), max_length=10)
    color = models.CharField(("Farbe"), max_length=20, null=True, blank=True)
    fg_color = models.CharField(("Schriftfarbe"), max_length=50, default="black", null=True, blank=True)
    beschreibung = models.TextField("Beschreibung", null=True, blank=True)
    activ = models.BooleanField(("Aktiv"), default=True)

    class Meta:
        verbose_name = ("Ausbilder")
        verbose_name_plural = ("Ausbilder")
        ordering = ['user']

    def __str__(self):
        if self.user:
           text = f"{self.user.first_name} {self.user.last_name} ({self.kuerzel})"
        else:
           text = f"{self.kuerzel}"
        return f"{text}"

class Beruf(models.Model):
    kuerzel = models.CharField(("Kürzel"), max_length=50)
    bezeichnung = models.CharField(("Bezeichnung"), max_length=50)
    beschreibung = models.TextField(("Beschreibung"), null=True, blank=True)
    aktiv = models.BooleanField(("aktiv"), default=True)    

    class Meta:
        verbose_name = ("Beruf")
        verbose_name_plural = ("Berufe")

    def __str__(self):
        return f"{self.bezeichnung} ({self.kuerzel})"

    def get_absolute_url(self):
        return reverse("Beruf_detail", kwargs={"pk": self.pk})

class Teilnehmer(models.Model):
    name = models.CharField(("Name"), max_length=100)
    beruf = models.ForeignKey(Beruf, verbose_name="Beruf", on_delete=models.CASCADE)
    gruppe = models.ForeignKey('Gruppe', verbose_name="Gruppe", on_delete=models.CASCADE)
    aktiv = models.BooleanField(("aktiv"), default=True)

    class Meta:
        verbose_name = ("Teilnehmer")
        verbose_name_plural = ("Teilnehmer")

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("Teilnehmer_detail", kwargs={"pk": self.pk})
    
class Gruppe(models.Model):
    kuerzel = models.CharField(("Kürzel"), max_length=10)
    bezeichnung = models.CharField(("Bezeichnung"), max_length=50)
    sprecher = models.ForeignKey(Teilnehmer, verbose_name="Gruppensprecher", on_delete=models.CASCADE, related_name="Gruppensprecher", null=True, blank=True)
    raum = models.CharField("Raum", max_length=50, null=True, blank=True)
    aktiv = models.BooleanField(("aktiv"), default=True)
    
    class Meta:
        verbose_name = ("Gruppe")
        verbose_name_plural = ("Gruppen")
        ordering = ['bezeichnung']

    def __str__(self):
        return f"{self.bezeichnung} ({self.sprecher})"

    def get_absolute_url(self):
        return reverse("Gruppe_detail", kwargs={"pk": self.pk})
    
class Team(models.Model):
    name = models.CharField(("Bezeichnung"), max_length=50, unique=True)
    comment = models.TextField(("Beschreibung"), null=True, blank=True)
    members = models.ManyToManyField(Ausbilder, verbose_name=("Ausbilder"), blank=True)
    groups = models.ManyToManyField(Gruppe, verbose_name=("Gruppen"), blank=True)
    activ = models.BooleanField(("Aktiv"), default=True)
    teamleiter = models.ForeignKey(Ausbilder, verbose_name="Teamleiter", on_delete=models.CASCADE, null=True, blank=True, related_name="Teamleiter")
    aktiv = models.BooleanField(("aktiv"), default=True)

    class Meta:
        verbose_name = ("Team")
        verbose_name_plural = ("Teams")
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("Team_detail", kwargs={"pk": self.pk})
