import psycopg2
from tabulate import tabulate
import os

# Конфігурація БД з docker-compose.yml
# Для локального запуску використовуємо localhost:5433
# Для запуску в контейнері використовуємо db:5432
DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'port': int(os.environ.get('DB_PORT', 5433)),  # 5433 для зовнішнього підключення
    'database': os.environ.get('DB_NAME', 'ford_autoshop'),
    'user': os.environ.get('DB_USER', 'ford_user'),
    'password': os.environ.get('DB_PASSWORD', 'ford_password')
}


def create_connection():
    """Створення підключення до БД"""
    return psycopg2.connect(**DB_CONFIG)


def get_table_structure(table_name):
    """Отримання структури таблиці"""
    conn = create_connection()
    cur = conn.cursor()
    cur.execute(f"""
        SELECT
            column_name,
            data_type,
            character_maximum_length,
            is_nullable,
            column_default
        FROM information_schema.columns
        WHERE LOWER(table_name) = LOWER('{table_name}')
        ORDER BY ordinal_position
    """)
    result = cur.fetchall()
    headers = [desc[0] for desc in cur.description]
    cur.close()
    conn.close()
    return result, headers


def get_table_data(table_name):
    """Отримання даних з таблиці"""
    conn = create_connection()
    cur = conn.cursor()
    cur.execute(f'SELECT * FROM "{table_name}"')
    result = cur.fetchall()
    headers = [desc[0] for desc in cur.description]
    cur.close()
    conn.close()
    return result, headers


def print_table_info(table_name):
    """Виведення інформації про таблицю"""
    print(f"\n{'='*80}")
    print(f"ТАБЛИЦЯ: {table_name.upper()}")
    print(f"{'='*80}\n")
    
    try:
        structure, structure_headers = get_table_structure(table_name)
        print("СТРУКТУРА:")
        print(tabulate(structure, headers=structure_headers, tablefmt="grid"))
        print()
        
        data, data_headers = get_table_data(table_name)
        print("ДАНІ:")
        if data:
            print(tabulate(data, headers=data_headers, tablefmt="grid"))
        else:
            print("Таблиця порожня")
        print()
    except Exception as e:
        print(f"Помилка при отриманні інформації про таблицю: {e}\n")


def print_query_result(title, query, params=None):
    """Виведення результату запиту"""
    print(f"\n{'='*80}")
    print(f"ЗАПИТ: {title}")
    print(f"{'='*80}\n")
    
    try:
        conn = create_connection()
        cur = conn.cursor()
        if params:
            cur.execute(query, params)
        else:
            cur.execute(query)
        data = cur.fetchall()
        headers = [desc[0] for desc in cur.description]
        cur.close()
        conn.close()
        
        if data:
            print(tabulate(data, headers=headers, tablefmt="grid"))
        else:
            print("Результати відсутні")
        print()
    except Exception as e:
        print(f"Помилка виконання запиту: {e}\n")


def main():
    """Головна функція"""
    tables = ['Клієнти', 'Автомобілі', 'Ремонт']
    
    print("="*80)
    print("ПЕРЕГЛЯД БАЗИ ДАНИХ АВТО МАЙСТЕРНІ FORD")
    print("="*80)
    
    # Виведення інформації про всі таблиці
    for table in tables:
        print_table_info(table)
    
    # Приклади запитів
    print_query_result(
        "1. Всі клієнти, відсортовані по назві компанії",
        'SELECT * FROM "Клієнти" ORDER BY "Назва_компанії_клієнта"'
    )
    
    print_query_result(
        "2. Автомобілі з інформацією про клієнтів",
        '''
        SELECT 
            a."Код_автомобіля",
            a."Марка_автомобіля",
            a."Вартість_нової_машини",
            k."Назва_компанії_клієнта",
            k."Контактна_особа"
        FROM "Автомобілі" a
        JOIN "Клієнти" k ON a."Код_клієнта" = k."Код_клієнта"
        ORDER BY a."Код_автомобіля"
        '''
    )
    
    print_query_result(
        "3. Ремонти з розрахунком загальної вартості",
        '''
        SELECT 
            r."Код_ремонту",
            r."Дата_початку_ремонту",
            a."Марка_автомобіля",
            r."Тип_ремонту",
            r."Вартість_однієї_години_ремонту",
            r."Кількість_годин",
            r."Знижка",
            (r."Вартість_однієї_години_ремонту" * r."Кількість_годин" * (1 - r."Знижка" / 100)) as "Загальна_вартість"
        FROM "Ремонт" r
        JOIN "Автомобілі" a ON r."Код_автомобіля" = a."Код_автомобіля"
        ORDER BY r."Дата_початку_ремонту" DESC
        '''
    )
    
    print_query_result(
        "4. Кількість автомобілів по марках",
        '''
        SELECT 
            "Марка_автомобіля",
            COUNT(*) as "Кількість"
        FROM "Автомобілі"
        GROUP BY "Марка_автомобіля"
        ORDER BY "Кількість" DESC
        '''
    )
    
    print_query_result(
        "5. Загальна вартість ремонтів по типах",
        '''
        SELECT 
            "Тип_ремонту",
            COUNT(*) as "Кількість_ремонтів",
            SUM("Вартість_однієї_години_ремонту" * "Кількість_годин" * (1 - "Знижка" / 100)) as "Загальна_вартість"
        FROM "Ремонт"
        GROUP BY "Тип_ремонту"
        ORDER BY "Загальна_вартість" DESC
        '''
    )
    
    print_query_result(
        "6. Клієнти з кількістю автомобілів та ремонтів",
        '''
        SELECT 
            k."Назва_компанії_клієнта",
            COUNT(DISTINCT a."Код_автомобіля") as "Кількість_автомобілів",
            COUNT(DISTINCT r."Код_ремонту") as "Кількість_ремонтів"
        FROM "Клієнти" k
        LEFT JOIN "Автомобілі" a ON k."Код_клієнта" = a."Код_клієнта"
        LEFT JOIN "Ремонт" r ON a."Код_автомобіля" = r."Код_автомобіля"
        GROUP BY k."Код_клієнта", k."Назва_компанії_клієнта"
        ORDER BY "Кількість_ремонтів" DESC
        '''
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"✗ Помилка: {e}")
        import traceback
        traceback.print_exc()

