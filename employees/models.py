from django.db import models

# Create your models here.
class Employee(models.Model):
    emp_id = models.CharField(max_length=30)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    position = models.CharField(max_length=50)
    date_of_hire = models.DateField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = "Employee"
        verbose_name_plural = "Employees"
        ordering = ['last_name', 'first_name']

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def is_manager(self):
        return self.position.lower() == 'manager'

    def email_domain(self):
        return self.email.split('@')[-1] if '@' in self.email else None