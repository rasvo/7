from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=300)


    def __str__(self):
        return self.name



class Car(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    color = models.CharField(max_length=50, default='white')
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    price = models.IntegerField(default=20000)
    year = models.IntegerField(default=2022)
    condition = models.TextField(null=True, blank=True)


    def __str__(self):
        return f" Brand -> {self.brand}, Nomi: {self.name},"


