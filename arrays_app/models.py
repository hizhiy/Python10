from django.db import models
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator


class Клієнти(models.Model):
    """Модель для таблиці Клієнти"""
    Код_клієнта = models.AutoField(primary_key=True, verbose_name='Код клієнта')
    Назва_компанії_клієнта = models.CharField(max_length=100, verbose_name='Назва компанії клієнта')
    Розрахунковий_рахунок = models.CharField(max_length=20, unique=True, verbose_name='Розрахунковий рахунок')
    Телефон = models.CharField(
        max_length=20,
        verbose_name='Телефон',
        validators=[RegexValidator(regex=r'^\+?[0-9]{10,15}$', message='Невірний формат телефону')]
    )
    Контактна_особа = models.CharField(max_length=100, verbose_name='Контактна особа')
    Адреса = models.CharField(max_length=200, verbose_name='Адреса')
    
    class Meta:
        db_table = 'Клієнти'
        verbose_name = 'Клієнт'
        verbose_name_plural = 'Клієнти'
        ordering = ['Код_клієнта']
    
    def __str__(self):
        return f"{self.Назва_компанії_клієнта} ({self.Контактна_особа})"


class Автомобілі(models.Model):
    """Модель для таблиці Автомобілі"""
    МАРКИ_CHOICES = [
        ('fiesta', 'Fiesta'),
        ('focus', 'Focus'),
        ('fusion', 'Fusion'),
        ('mondeo', 'Mondeo'),
    ]
    
    Код_автомобіля = models.AutoField(primary_key=True, verbose_name='Код автомобіля')
    Марка_автомобіля = models.CharField(
        max_length=20,
        choices=МАРКИ_CHOICES,
        verbose_name='Марка автомобіля'
    )
    Вартість_нової_машини = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
        verbose_name='Вартість нової машини'
    )
    Код_клієнта = models.ForeignKey(
        Клієнти,
        on_delete=models.CASCADE,
        db_column='Код_клієнта',
        verbose_name='Клієнт'
    )
    
    class Meta:
        db_table = 'Автомобілі'
        verbose_name = 'Автомобіль'
        verbose_name_plural = 'Автомобілі'
        ordering = ['Код_автомобіля']
    
    def __str__(self):
        return f"{self.get_Марка_автомобіля_display()} (Клієнт: {self.Код_клієнта.Назва_компанії_клієнта})"


class Ремонт(models.Model):
    """Модель для таблиці Ремонт"""
    ТИПИ_РЕМОНТУ_CHOICES = [
        ('гарантійний', 'Гарантійний'),
        ('плановий', 'Плановий'),
        ('капітальний', 'Капітальний'),
    ]
    
    Код_ремонту = models.AutoField(primary_key=True, verbose_name='Код ремонту')
    Дата_початку_ремонту = models.DateField(verbose_name='Дата початку ремонту')
    Код_автомобіля = models.ForeignKey(
        Автомобілі,
        on_delete=models.CASCADE,
        db_column='Код_автомобіля',
        verbose_name='Автомобіль'
    )
    Тип_ремонту = models.CharField(
        max_length=20,
        choices=ТИПИ_РЕМОНТУ_CHOICES,
        verbose_name='Тип ремонту'
    )
    Вартість_однієї_години_ремонту = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
        verbose_name='Вартість однієї години ремонту'
    )
    Знижка = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(10)],
        verbose_name='Знижка (%)'
    )
    Кількість_годин = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
        verbose_name='Кількість годин'
    )
    
    class Meta:
        db_table = 'Ремонт'
        verbose_name = 'Ремонт'
        verbose_name_plural = 'Ремонти'
        ordering = ['-Дата_початку_ремонту']
    
    def __str__(self):
        return f"Ремонт #{self.Код_ремонту} ({self.get_Тип_ремонту_display()})"
    
    def get_total_cost(self):
        """Розрахунок загальної вартості ремонту з урахуванням знижки"""
        total = float(self.Вартість_однієї_години_ремонту) * float(self.Кількість_годин)
        discount = total * (float(self.Знижка) / 100)
        return total - discount

