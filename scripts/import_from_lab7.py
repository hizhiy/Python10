import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'arrays_project.settings')
django.setup()

from arrays_app.models import Array, ArrayElement
from pathlib import Path
import random


def import_array_from_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        first_line = lines[0].strip()
        values = [int(x) for x in first_line.split()]
    
    arr = Array.objects.create(
        size=len(values),
        description=f"Імпортовано з lab7: {Path(file_path).name}"
    )
    
    for pos, val in enumerate(values, 1):
        ArrayElement.objects.create(
            array=arr,
            position=pos,
            value=val
        )
    
    print(f"✓ Створено масив #{arr.id} з {len(values)} елементами")
    return arr


if __name__ == '__main__':
    lab7_data_path = Path(__file__).parent.parent.parent / 'lab7' / 'data' / 'array.txt'
    
    if lab7_data_path.exists():
        print(f"Імпортую дані з {lab7_data_path}")
        import_array_from_file(lab7_data_path)
    else:
        print(f"Файл не знайдено: {lab7_data_path}")
        print("Створюю тестовий масив...")
        
        arr = Array.objects.create(size=42, description="Тестовий масив")
        
        values = []
        for i in range(17):
            values.append(random.randint(101, 199))
        for i in range(13):
            values.append(0)
        for i in range(12):
            values.append(random.randint(1, 100))
        
        random.shuffle(values)
        
        for pos, val in enumerate(values, 1):
            ArrayElement.objects.create(array=arr, position=pos, value=val)
        
        print(f"✓ Створено тестовий масив #{arr.id}")
