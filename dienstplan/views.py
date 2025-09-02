from django.shortcuts import get_object_or_404, redirect, render
import datetime
import time
import locale
from django.contrib.auth import authenticate, login, logout

from stammdaten.models import Team, Ausbilder
# Create your views here.

def user_login(request):
    name = request.POST['name']
    password = request.POST['password']
    cont = request.POST['cont']
    user = authenticate(request, username=name, password=password)
    if user is not None:
        login(request, user)
    return redirect(cont)
    # Redirect to a success page.

def user_logout(request):
    cont = request.POST['cont']
    logout(request)
    return redirect(cont)

def plan(request, team, year, kw):
    # Aktelles Team laden
    team = get_object_or_404(Team, id=team)

    # Alle Teams laden
    teams = Team.objects.filter(aktiv = True)
    # Aktuelle URL für Rückkehr von Anmeldung definieren
    return_aim = f"/plan/{team.id}/{year}/{kw}"

    # Dem Team zugeordnete Gruppe laden
    team_lst_members = team.members.filter(aktiv=True)
    
    
    d = f"{year}-W{kw}"
    r = datetime.datetime.strptime(d + '-1', "%Y-W%W-%w")

    if request.user.id is not None:                             # User ist angemeldet
        aubi_ds  = Ausbilder.objects.get(user=request.user)     # User ist Teil des Teams
        editable = aubi_ds in list(team_lst_members)
    else:
        editable = False
   
    content = {
        "cont": return_aim,                     # URL Rückkehr nach Anmeldung
        "editable": editable,                   # ist Aubi Team Gruppe zugeordnet
        "teams": teams,                         # Vorhandene Teams
    }
    print(content)
    return render(request, "plan.html", content)