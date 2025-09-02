from django.contrib import admin

from .models import Ausbilder, Beruf, Teilnehmer, Gruppe, Team
# Register your models here.

admin.site.register(Ausbilder)
admin.site.register(Beruf)
admin.site.register(Teilnehmer)
admin.site.register(Gruppe)
admin.site.register(Team)


