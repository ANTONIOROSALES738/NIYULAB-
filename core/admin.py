from django.contrib import admin
from .models import (
    Branch,
    Patient,
    TestCategory,
    LabTest,
    LabOrder,
    LabOrderDetail
)


# 🏢 SUCURSALES
@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


# 👤 PACIENTES
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "phone", "gender", "created_at")
    search_fields = ("first_name", "last_name", "phone")
    list_filter = ("gender", "created_at")
    ordering = ("-created_at",)


# 🧪 CATEGORÍAS
@admin.register(TestCategory)
class TestCategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


# 🧫 PRUEBAS
@admin.register(LabTest)
class LabTestAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price")
    list_filter = ("category",)
    search_fields = ("name",)


# 📄 ORDENES
class LabOrderDetailInline(admin.TabularInline):
    model = LabOrderDetail
    extra = 1


@admin.register(LabOrder)
class LabOrderAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "branch", "status", "created_at")
    list_filter = ("status", "branch", "created_at")
    search_fields = ("patient__first_name", "patient__last_name")
    inlines = [LabOrderDetailInline]
    ordering = ("-created_at",)


# 🧾 DETALLES
@admin.register(LabOrderDetail)
class LabOrderDetailAdmin(admin.ModelAdmin):
    list_display = ("order", "test", "result")
    search_fields = ("test__name",)