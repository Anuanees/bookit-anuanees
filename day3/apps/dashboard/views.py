from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from apps.accounts.models import User
from apps.bookings.models import Booking
from apps.catalog.models import Service


@login_required
def home(request):
    context = {
        "total_bookings": Booking.objects.count(),
        "pending_bookings": Booking.objects.filter(
            status=Booking.Status.PENDING
        ).count(),
        "total_customers": User.objects.filter(
            role=User.Role.CUSTOMER
        ).count(),
        "total_services": Service.objects.filter(is_active=True).count(),
    }
    return render(request, "dashboard/home.html", context)
