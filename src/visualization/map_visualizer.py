import folium
from folium import plugins
import pandas as pd
from typing import List, Dict, Tuple
import json

class MapVisualizer:
    def __init__(self, center_lat: float = 55.7558, center_lon: float = 37.6173):
        self.map = folium.Map(location=[center_lat, center_lon], zoom_start=4)
        
    def add_migration_flows(self, 
                          city_coordinates: Dict[str, Tuple[float, float]],
                          migration_patterns: List[Dict],
                          flow_data: List[List[float]]):
        """
        Добавление миграционных потоков на карту
        """
        # Добавление городов
        for city, (lat, lon) in city_coordinates.items():
            folium.CircleMarker(
                location=[lat, lon],
                radius=10,
                popup=city,
                color='red',
                fill=True
            ).add_to(self.map)
        
        # Добавление потоков миграции
        for pattern in migration_patterns:
            cities = list(pattern['itemsets'])
            if len(cities) >= 2:
                for i in range(len(cities)-1):
                    start_city = cities[i]
                    end_city = cities[i+1]
                    start_coords = city_coordinates[start_city]
                    end_coords = city_coordinates[end_city]
                    
                    folium.PolyLine(
                        locations=[[start_coords[0], start_coords[1]],
                                 [end_coords[0], end_coords[1]]],
                        weight=2,
                        color='blue',
                        opacity=0.8
                    ).add_to(self.map)
    
    def add_heatmap(self, city_coordinates: Dict[str, Tuple[float, float]], 
                   flow_data: List[List[float]]):
        """
        Добавление тепловой карты миграционных потоков
        """
        heat_data = []
        for city, (lat, lon) in city_coordinates.items():
            heat_data.append([lat, lon, flow_data[0][0]])  # Используем первый компонент PCA
        
        plugins.HeatMap(heat_data).add_to(self.map)
    
    def save_map(self, filename: str = 'migration_map.html'):
        """
        Сохранение карты в HTML файл
        """
        self.map.save(filename)
        return filename 