from django.db import models

# Create your models here.
class User(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    date_of_birth = models.DateField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = "Student"
        verbose_name_plural = "Students"
        ordering = ['last_name', 'first_name']

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def is_adult(self):
        from datetime import date
        return (date.today() - self.date_of_birth).days >= 18 * 365.25

    def email_domain(self):
        return self.email.split('@')[-1] if '@' in self.email else None