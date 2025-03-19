# Миграционная карта с анализом паттернов

Этот проект представляет собой систему для визуализации и анализа миграционных потоков между городами с использованием методов машинного обучения.

## Функциональность

- Анализ миграционных паттернов с помощью алгоритма FP-growth
- Уменьшение размерности данных с помощью PCA
- Интерактивная визуализация на карте с использованием Folium
- REST API для обработки данных

## Установка

1. Создайте виртуальное окружение:
```bash
python -m venv venv
source venv/bin/activate  # для Linux/Mac
# или
venv\Scripts\activate  # для Windows
```

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

## Использование

1. Запустите API сервер:
```bash
uvicorn src.api.main:app --reload
```

2. Отправьте POST запрос на `/analyze` с данными о миграции и координатами городов.

3. Используйте визуализатор для создания интерактивной карты:
```python
from src.visualization.map_visualizer import MapVisualizer

visualizer = MapVisualizer()
visualizer.add_migration_flows(city_coordinates, migration_patterns, flow_data)
visualizer.add_heatmap(city_coordinates, flow_data)
visualizer.save_map('migration_map.html')
```

## Формат данных

### Входные данные для API

```json
{
    "migration_data": [
        {
            "migration_id": "1",
            "city": "Москва",
            "timestamp": "2023-01-01",
            "count": 100
        }
    ],
    "city_coordinates": [
        {
            "city": "Москва",
            "latitude": 55.7558,
            "longitude": 37.6173
        }
    ]
}
```

## Лицензия

MIT
