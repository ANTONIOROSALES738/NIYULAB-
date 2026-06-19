from django.db import models


# 👤 PACIENTES
class Patient(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)

    gender = models.CharField(max_length=10, choices=[
        ("M", "Masculino"),
        ("F", "Femenino"),
        ("O", "Otro")
    ])

    birth_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


# 🧪 CATEGORÍAS DE PRUEBAS
class TestCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name


# 🧫 PRUEBAS DE LABORATORIO
class LabTest(models.Model):
    name = models.CharField(max_length=150)
    category = models.ForeignKey(TestCategory, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


# 📄 ORDEN DE LABORATORIO
class LabOrder(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(max_length=20, choices=[
        ("pending", "Pendiente"),
        ("in_progress", "En proceso"),
        ("completed", "Completado")
    ], default="pending")

    def __str__(self):
        return f"Orden #{self.id} - {self.patient}"


# 🧾 DETALLE DE ORDEN (PRUEBAS Y RESULTADOS)
class LabOrderDetail(models.Model):
    order = models.ForeignKey(LabOrder, on_delete=models.CASCADE)
    test = models.ForeignKey(LabTest, on_delete=models.CASCADE)

    result = models.TextField(null=True, blank=True)
    reference_value = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return f"{self.order} - {self.test}"

        class Branch(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

        class Patient(models.Model):
    name = models.CharField(max_length=100)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)

    class LabOrder(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    