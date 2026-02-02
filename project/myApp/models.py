from django.db import models
from django.db.models import CASCADE


class Street (models.Model):
    name = models.CharField(max_length=50)

class PunktVidachi (models.Model):
    index = models.CharField(max_length=6)
    city = models.CharField(max_length=100)
    street = models.ForeignKey(Street, on_delete=CASCADE)
    house = models.IntegerField()

class Supplier (models.Model):
    name = models.CharField(max_length=100)

class Producer (models.Model):
    name = models.CharField(max_length=100)

class Role (models.Model):
    role = models.CharField(max_length=100)

class Status (models.Model):
    name = models.CharField(max_length=100)

class Users (models.Model):
    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100)
    role = models.ForeignKey(Role, on_delete=CASCADE)
    login = models.CharField(max_length=40)
    password = models.CharField(max_length=16)
    super = models.BooleanField(default=False)
    mail = models.EmailField()

class Article (models.Model):
    article = models.CharField(max_length=10)

class Product (models.Model):
    article = models.ForeignKey(Article, on_delete=CASCADE)
    name = models.CharField(max_length=50)
    unit = models.CharField(max_length=10)
    price = models.FloatField()
    supplier = models.ForeignKey(Supplier, on_delete=CASCADE)
    producer = models.ForeignKey(Producer, on_delete=CASCADE)
    category = models.CharField(max_length=25)
    sale = models.IntegerField()
    quanity = models.IntegerField()
    description = models.TextField()
    image = models.ImageField()

class Order (models.Model):
    order_date = models.DateField()
    delivery_date = models.DateField()
    punkt = models.ForeignKey(PunktVidachi, on_delete=CASCADE)
    client = models.ForeignKey(Users, on_delete=CASCADE)
    code = models.IntegerField()
    status = models.ForeignKey(Status, on_delete=CASCADE)

class ArticleOrder (models.Model):
    article = models.ForeignKey(Article, on_delete=CASCADE)
    quanity = models.IntegerField()
    order = models.ForeignKey(Order, on_delete=CASCADE)



