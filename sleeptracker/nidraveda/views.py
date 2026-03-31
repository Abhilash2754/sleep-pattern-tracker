from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from datetime import datetime
from .models import SleepEntry

def landing(request):
    return render(request,'landing.html')
# 🏠 Home Page
def home(request):
    return render(request, 'home.html')


# 🌙 Sleep Entry Page (Login Required)
@login_required
def sleep_entry(request):

    if request.method == "POST":
        sleep_time = request.POST.get('sleep_time')
        wake_time = request.POST.get('wake_time')
        quality = request.POST.get('quality')
        disturbance = request.POST.get('disturbance')

        # Dosha Logic
        if quality == "Poor":
            dosha = "Vata"
        elif disturbance == "Yes":
            dosha = "Pitta"
        else:
            dosha = "Kapha"

        # Save to Database
        entry = SleepEntry.objects.create(
            sleep_time=sleep_time,
            wake_time=wake_time,
            quality=quality,
            disturbance=disturbance,
            dosha=dosha
        )

        return redirect('result', entry_id=entry.id)

    return render(request, 'sleep_entry.html')


# 🌿 Result Page (Login Required)
@login_required
def result(request, entry_id):

    entry = get_object_or_404(SleepEntry, id=entry_id)
    dosha = entry.dosha

    # =========================
    # Sleep Score Logic
    # =========================
    sleep_score = 80  # default

    if entry.quality == "Poor":
        sleep_score -= 30
    if entry.disturbance == "Yes":
        sleep_score -= 20

    if sleep_score < 0:
        sleep_score = 40

    # =========================
    # Score Category + Color
    # =========================
    if sleep_score >= 85:
        score_status = "Excellent"
        chart_color = "#2ECC71"  # green
    elif sleep_score >= 70:
        score_status = "Good"
        chart_color = "#3498DB"  # blue
    elif sleep_score >= 50:
        score_status = "Average"
        chart_color = "#F39C12"  # orange
    else:
        score_status = "Poor"
        chart_color = "#E74C3C"  # red

    # =========================
    # Dosha Based Tips
    # =========================
    if dosha == "Vata":
        tips = [
            "Sleep at the same time daily.",
            "Practice meditation before bed.",
            "Avoid mobile 1 hour before sleep.",
            "Drink warm milk.",
            "Keep room warm and calm."
        ]
        dosha_color = "#8E44AD"  # purple

    elif dosha == "Pitta":
        tips = [
            "Avoid spicy food at night.",
            "Sleep before 10 PM.",
            "Keep room cool.",
            "Do deep breathing.",
            "Avoid late-night work."
        ]
        dosha_color = "#E74C3C"  # red

    else:  # Kapha
        tips = [
            "Wake up early.",
            "Avoid daytime naps.",
            "Exercise daily.",
            "Avoid heavy dinner.",
            "Maintain active lifestyle."
        ]
        dosha_color = "#27AE60"  # green

    return render(request, 'result.html', {
        'dosha': dosha,
        'sleep_score': sleep_score,
        'score_status': score_status,
        'tips': tips,
        'chart_color': chart_color,
        'dosha_color': dosha_color
    })


# 📜 History Page (Login Required)
@login_required
def history(request):
    records = SleepEntry.objects.all().order_by('-id')
    return render(request, 'history.html', {'records': records})


# ℹ About Page
def about(request):
    return render(request, 'about.html')


# 🔐 Login View
def login_view(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('sleep_entry')
        else:
            return render(request, "login.html", {
                "error": "Invalid username or password"
            })

    return render(request, "login.html")


# 📝 Register View
def register_view(request):

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            return render(request, "register.html", {
                "error": "Passwords do not match"
            })

        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1
            )

            login(request, user)
            return redirect('sleep_entry')

        except IntegrityError:
            return render(request, "register.html", {
                "error": "Username already exists"
            })

    return render(request, "register.html")
