import pandas as pd
from typing import Dict, List, Tuple

# Координаты городов
CITY_COORDINATES: Dict[str, Tuple[float, float]] = {
    "Москва": (55.7558, 37.6173),
    "Санкт-Петербург": (59.9343, 30.3061),
    "Новосибирск": (55.0084, 82.9357),
    "Екатеринбург": (56.8389, 60.6057),
    "Казань": (55.7887, 49.1221),
    "Нижний Новгород": (56.2965, 43.9361),
    "Челябинск": (55.1644, 61.4368),
    "Самара": (53.1959, 50.1001),
    "Омск": (54.9885, 73.3242),
    "Ростов-на-Дону": (47.2221, 39.7203)
}

def generate_sample_migration_data() -> pd.DataFrame:
    """
    Генерация тестовых данных о миграции
    """
    data = []
    migration_id = 1
    
    # Создаем несколько миграционных потоков
    migration_patterns = [
        ["Москва", "Санкт-Петербург", "Новосибирск"],
        ["Казань", "Москва", "Екатеринбург"],
        ["Нижний Новгород", "Москва", "Ростов-на-Дону"],
        ["Самара", "Москва", "Омск"],
        ["Челябинск", "Екатеринбург", "Новосибирск"]
    ]
    
    for pattern in migration_patterns:
        for city in pattern:
            data.append({
                'migration_id': str(migration_id),
                'city': city,
                'timestamp': '2023-01-01',
                'count': 100
            })
        migration_id += 1
    
    return pd.DataFrame(data)

def get_city_coordinates_list() -> List[Dict]:
    """
    Получение списка координат городов в формате для API
    """
    return [
        {"city": city, "latitude": lat, "longitude": lon}
        for city, (lat, lon) in CITY_COORDINATES.items()
    ] 