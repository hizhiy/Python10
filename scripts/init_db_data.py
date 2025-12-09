"""
Скрипт для заповнення бази даних тестовими даними
Використовується для ініціалізації БД після створення таблиць
"""
import os
import sys
import django

# Додаємо кореневу директорію проекту до шляху
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'arrays_project.settings')
django.setup()

from arrays_app.models import Клієнти, Автомобілі, Ремонт
from decimal import Decimal
from datetime import date


def init_data():
    """Заповнення БД тестовими даними"""
    
    # Перевірка чи є дані
    if Клієнти.objects.count() > 0:
        print("✓ Дані вже існують в базі")
        return
    
    # Вставка клієнтів
    clients_data = [
        ('ТОВ "АвтоТрейд"', 'UA12345678901234567', '+380501234567', 'Іван Петренко', 'вул. Хрещатик, 1, Київ'),
        ('ПП "Швидкий сервіс"', 'UA23456789012345678', '+380502345678', 'Марія Коваленко', 'вул. Свободи, 25, Львів'),
        ('ТОВ "АвтоМастер"', 'UA34567890123456789', '+380503456789', 'Олександр Сидоренко', 'пр. Перемоги, 10, Харків'),
        ('ПП "АвтоДилер"', 'UA45678901234567890', '+380504567890', 'Олена Мельник', 'вул. Грушевського, 5, Одеса'),
        ('ТОВ "Форд Центр"', 'UA56789012345678901', '+380505678901', 'Дмитро Шевченко', 'вул. Бандери, 15, Дніпро'),
        ('ПП "АвтоСервіс Плюс"', 'UA67890123456789012', '+380506789012', 'Наталія Бондаренко', 'вул. Соборна, 30, Запоріжжя')
    ]
    
    clients = []
    for data in clients_data:
        client = Клієнти.objects.create(
            Назва_компанії_клієнта=data[0],
            Розрахунковий_рахунок=data[1],
            Телефон=data[2],
            Контактна_особа=data[3],
            Адреса=data[4]
        )
        clients.append(client)
    
    print(f"✓ Створено {len(clients)} клієнтів")
    
    # Вставка автомобілів
    cars_data = [
        ('fiesta', Decimal('15000.00'), 0),
        ('focus', Decimal('20000.00'), 0),
        ('fusion', Decimal('25000.00'), 1),
        ('mondeo', Decimal('30000.00'), 1),
        ('fiesta', Decimal('15000.00'), 2),
        ('focus', Decimal('20000.00'), 2),
        ('fusion', Decimal('25000.00'), 3),
        ('mondeo', Decimal('30000.00'), 3),
        ('fiesta', Decimal('15000.00'), 4),
        ('focus', Decimal('20000.00'), 4),
        ('fusion', Decimal('25000.00'), 5),
        ('mondeo', Decimal('30000.00'), 5),
        ('fiesta', Decimal('15000.00'), 0),
        ('focus', Decimal('20000.00'), 1),
        ('mondeo', Decimal('30000.00'), 2)
    ]
    
    cars = []
    for data in cars_data:
        car = Автомобілі.objects.create(
            Марка_автомобіля=data[0],
            Вартість_нової_машини=data[1],
            Код_клієнта=clients[data[2]]
        )
        cars.append(car)
    
    print(f"✓ Створено {len(cars)} автомобілів")
    
    # Вставка ремонтів
    repairs_data = [
        (date(2024, 1, 15), 0, 'гарантійний', Decimal('50.00'), Decimal('0.00'), Decimal('2.5')),
        (date(2024, 2, 10), 1, 'плановий', Decimal('60.00'), Decimal('5.00'), Decimal('3.0')),
        (date(2024, 2, 20), 2, 'капітальний', Decimal('80.00'), Decimal('10.00'), Decimal('8.0')),
        (date(2024, 3, 5), 3, 'гарантійний', Decimal('50.00'), Decimal('0.00'), Decimal('1.5')),
        (date(2024, 3, 12), 4, 'плановий', Decimal('55.00'), Decimal('3.00'), Decimal('4.0')),
        (date(2024, 3, 25), 5, 'капітальний', Decimal('85.00'), Decimal('8.00'), Decimal('10.0')),
        (date(2024, 4, 8), 6, 'гарантійний', Decimal('50.00'), Decimal('0.00'), Decimal('2.0')),
        (date(2024, 4, 15), 7, 'плановий', Decimal('65.00'), Decimal('5.00'), Decimal('5.0')),
        (date(2024, 4, 22), 8, 'капітальний', Decimal('90.00'), Decimal('10.00'), Decimal('12.0')),
        (date(2024, 5, 3), 9, 'гарантійний', Decimal('50.00'), Decimal('0.00'), Decimal('1.0')),
        (date(2024, 5, 10), 10, 'плановий', Decimal('70.00'), Decimal('7.00'), Decimal('6.0')),
        (date(2024, 5, 18), 11, 'капітальний', Decimal('95.00'), Decimal('9.00'), Decimal('15.0')),
        (date(2024, 6, 1), 12, 'гарантійний', Decimal('50.00'), Decimal('0.00'), Decimal('3.0')),
        (date(2024, 6, 10), 13, 'плановий', Decimal('75.00'), Decimal('6.00'), Decimal('4.5')),
        (date(2024, 6, 20), 14, 'капітальний', Decimal('100.00'), Decimal('10.00'), Decimal('20.0'))
    ]
    
    repairs = []
    for data in repairs_data:
        repair = Ремонт.objects.create(
            Дата_початку_ремонту=data[0],
            Код_автомобіля=cars[data[1]],
            Тип_ремонту=data[2],
            Вартість_однієї_години_ремонту=data[3],
            Знижка=data[4],
            Кількість_годин=data[5]
        )
        repairs.append(repair)
    
    print(f"✓ Створено {len(repairs)} ремонтів")
    print("✓ База даних успішно заповнена тестовими даними")


if __name__ == "__main__":
    try:
        init_data()
    except Exception as e:
        print(f"✗ Помилка: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

