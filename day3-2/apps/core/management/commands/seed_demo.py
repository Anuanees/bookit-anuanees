from datetime import datetime, time, timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.accounts.models import User
from apps.catalog.models import Service
from apps.bookings.models import Booking


class Command(BaseCommand):
    help = "Create demo services, customers and bookings"

    def handle(self, *args, **options):
        services_data = [
            {
                "name": "Full Car Wash",
                "description": "Complete exterior and interior car cleaning",
                "duration_minutes": 60,
                "price": 599,
            },
            {
                "name": "Interior Detailing",
                "description": "Deep interior cleaning and detailing",
                "duration_minutes": 90,
                "price": 999,
            },
        ]

        services = []
        for data in services_data:
            service, _ = Service.objects.update_or_create(
                name=data["name"],
                defaults=data,
            )
            services.append(service)

        customers = []
        for i in range(1, 11):
            user, created = User.objects.get_or_create(
                username=f"demo_customer_{i}",
                defaults={
                    "first_name": f"Demo{i}",
                    "last_name": "Customer",
                    "email": f"customer{i}@example.com",
                    "role": User.Role.CUSTOMER,
                },
            )
            if created:
                user.set_unusable_password()
                user.save()
            customers.append(user)

        today = timezone.localdate()
        created_count = 0

        for i in range(200):
            day = today + timedelta(days=i // 10)
            booking_time = time(hour=9 + (i % 8))
            naive_datetime = datetime.combine(day, booking_time)
            booking_date = timezone.make_aware(naive_datetime)

            _, created = Booking.objects.get_or_create(
                customer=customers[i % 10],
                service=services[i % 2],
                booking_date=booking_date,
                defaults={
                    "status": Booking.Status.PENDING,
                    "notes": "Demo booking",
                },
            )
            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded 200 bookings, 10 customers. "
                f"New bookings created: {created_count}"
            )
        )
