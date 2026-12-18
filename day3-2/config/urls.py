from django.urls import include, path
from django.http import HttpResponse

def home(request):
    return HttpResponse("BookIt Django project is running!")

urlpatterns = [
    path("", home, name="home"),
    path("accounts/", include("apps.accounts.urls")),
    path("dashboard/", include("apps.dashboard.urls")),
]
