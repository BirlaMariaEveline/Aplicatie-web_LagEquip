from django.db import models
from django.contrib.auth.models import User


class Equipment(models.Model):
    nume = models.CharField(max_length=100)
    categorie = models.CharField(max_length=100)
    descriere = models.TextField()
    cantitate = models.IntegerField(default=1)

    def __str__(self):
        return self.nume

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    grupa = models.CharField(max_length=20)
    email_confirmat = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.grupa}"

class Reservation(models.Model):
    STATUS_CHOICES = [
        ('in_asteptare', 'În așteptare'),
        ('imprumutat', 'Împrumutat'),
        ('finalizat', 'Finalizat'),
        ('problema', 'Problemă'),
    ]

    student_nume = models.CharField(max_length=100)
    student_email = models.EmailField()
    echipament = models.ForeignKey(Equipment, on_delete=models.CASCADE)
    cantitate_rezervata = models.IntegerField(default=1)
    data_preluare = models.DateField()
    data_returnare = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='in_asteptare'
    )
    descriere_problema = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.student_nume} - {self.echipament.nume}"

    def save(self, *args, **kwargs):
        if self.pk:
            rezervare_veche = Reservation.objects.get(pk=self.pk)

            if rezervare_veche.status != 'finalizat' and self.status == 'finalizat':
                self.echipament.cantitate += self.cantitate_rezervata
                self.echipament.save()

        super().save(*args, **kwargs)