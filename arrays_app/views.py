from django.shortcuts import render
from .models import Клієнти, Автомобілі, Ремонт


def index(request):
    """Головна сторінка з виводом всіх таблиць БД"""
    клієнти = Клієнти.objects.all().order_by('Код_клієнта')
    автомобілі = Автомобілі.objects.select_related('Код_клієнта').all().order_by('Код_автомобіля')
    ремонти = Ремонт.objects.select_related('Код_автомобіля__Код_клієнта').all().order_by('-Дата_початку_ремонту')
    
    context = {
        'клієнти': клієнти,
        'автомобілі': автомобілі,
        'ремонти': ремонти,
    }
    
    return render(request, 'arrays/index.html', context)

