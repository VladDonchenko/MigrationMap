# -*- coding: utf-8 -*-

import pandas as pd
from data_processing.migration_analyzer import MigrationAnalyzer
from visualization.map_visualizer import MapVisualizer
from data.sample_data import generate_sample_migration_data, CITY_COORDINATES

def main():
    # Генерация тестовых данных
    migration_data = generate_sample_migration_data()
    
    # Анализ данных
    analyzer = MigrationAnalyzer()
    results = analyzer.analyze_migration_flows(migration_data, CITY_COORDINATES)
    
    # Визуализация результатов
    visualizer = MapVisualizer()
    visualizer.add_migration_flows(
        CITY_COORDINATES,
        results['patterns'],
        results['reduced_data']
    )
    visualizer.add_heatmap(CITY_COORDINATES, results['reduced_data'])
    
    # Сохранение карты
    output_file = visualizer.save_map('migration_map.html')
    print(f"Карта сохранена в файл: {output_file}")
    
    # Вывод результатов анализа
    print("\nНайденные паттерны миграции:")
    for pattern in results['patterns']:
        print(f"Города: {pattern['itemsets']}, Поддержка: {pattern['support']:.2f}")
    
    print("\nОбъясненная дисперсия PCA:")
    for i, ratio in enumerate(results['explained_variance_ratio']):
        print(f"Компонента {i+1}: {ratio:.2f}")

if __name__ == "__main__":
    main() 