from django.contrib import admin
from .models import Patient, TestCategory, LabTest, LabOrder, LabOrderDetail


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "phone", "gender", "created_at")
    search_fields = ("first_name", "last_name", "phone")
    list_filter = ("gender", "created_at")
    ordering = ("-created_at",)


@admin.register(TestCategory)
class TestCategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(LabTest)
class LabTestAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price")
    list_filter = ("category",)
    search_fields = ("name",)


class LabOrderDetailInline(admin.TabularInline):
    model = LabOrderDetail
    extra = 1


@admin.register(LabOrder)
class LabOrderAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("patient__first_name", "patient__last_name")
    inlines = [LabOrderDetailInline]
    ordering = ("-created_at",)


@admin.register(LabOrderDetail)
class LabOrderDetailAdmin(admin.ModelAdmin):
    list_display = ("order", "test", "result")
    search_fields = ("test__name",)
    