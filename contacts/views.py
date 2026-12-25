from django.shortcuts import render
from .models import Contact

# Create your views here.
def index(request):
    contacts = Contact.objects.order_by("last_name", "first_name")

    return render(request, "contacts/index.html", {
        "contacts": contacts,
    })