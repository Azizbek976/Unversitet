from django.db import models
from django.db.models import SET_NULL, Choices


class Yonalish(models.Model):
    nom = models.CharField()
    aktiv = models.CharField()

    def __str__(self):
        return self.nom

class Fan(models.Model):
    nom = models.CharField()
    asosiy = models.BooleanField(True ,False)
    yonalish = models.ForeignKey(Yonalish , on_delete=SET_NULL , blank=True , null=True)

    def __str__(self):
        return self.nom

class Ustoz(models.Model):
    ism = models.CharField()
    yosh = models.CharField()
    jins = models.CharField(choices=(("Erkak" , "Erkak") , ("Ayol" , "Ayol")))
    daraja = models.CharField(choices=(("Bakalavr" , "Bakalavr") , ("Magistr" , "Magistr")))
    fan = models.ForeignKey(Fan , on_delete=SET_NULL , blank=True , null=True)

    def __str__(self):
        return self.ism