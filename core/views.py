from django.shortcuts import render
from .models import Patient, LabOrder, LabTest, Branch


def dashboard(request):
    context = {
        "patients_count": Patient.objects.count(),
        "orders_count": LabOrder.objects.count(),
        "tests_count": LabTest.objects.count(),
        "branches_count": Branch.objects.count(),
    }
    return render(request, "core/dashboard.html", context)
    