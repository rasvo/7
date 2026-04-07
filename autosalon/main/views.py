from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.http import HttpRequest, HttpResponse

from .models import Brand, Car


def home(request: HttpRequest):

    brands = Brand.objects.all()
    cars = Car.objects.all()

    context = {
        'brand': brands,
        'car': cars
    }
    return render(request, 'main/home.html', context)


def brand_detail(request, brand_id):
    brand = Brand.objects.get(id=brand_id)
    cars = Car.objects.filter(brand=brand)

    context = {
        'brand': brand,
        'cars': cars
    }
    return render(request, 'main/brand_detail.html', context)


def car_detail(request, car_id: int):
    car = get_object_or_404(Car, id=car_id)

    context = {
        'car': car
    }
    return render(request, 'main/car_detail.html', context)


def about(request: HttpRequest):
    return render(request, 'main/about.html')
