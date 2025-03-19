import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from mlxtend.frequent_patterns import fpgrowth
from mlxtend.preprocessing import TransactionEncoder
from typing import List, Dict, Tuple
import geopandas as gpd

class MigrationAnalyzer:
    def __init__(self, n_components: int = 2):
        self.pca = PCA(n_components=n_components)
        self.transaction_encoder = TransactionEncoder()
        
    def prepare_data(self, migration_data: pd.DataFrame) -> pd.DataFrame:
        """
        Подготовка данных для анализа
        """
        # Преобразование данных в формат транзакций
        transactions = migration_data.groupby('migration_id')['city'].agg(list).tolist()
        te_ary = self.transaction_encoder.fit(transactions).transform(transactions)
        return pd.DataFrame(te_ary, columns=self.transaction_encoder.columns_)
    
    def find_patterns(self, data: pd.DataFrame, min_support: float = 0.1) -> pd.DataFrame:
        """
        Поиск паттернов миграции с помощью FP-growth
        """
        return fpgrowth(data, min_support=min_support, use_colnames=True)
    
    def reduce_dimensions(self, data: pd.DataFrame) -> np.ndarray:
        """
        Уменьшение размерности с помощью PCA
        """
        return self.pca.fit_transform(data)
    
    def calculate_migration_flows(self, migration_data: pd.DataFrame) -> List[Dict]:
        """
        Расчет миграционных потоков между городами
        """
        flows = []
        for migration_id in migration_data['migration_id'].unique():
            # Получаем данные для текущего ID миграции
            migration_group = migration_data[migration_data['migration_id'] == migration_id]
            if len(migration_group) > 1:
                # Сортируем по timestamp, чтобы определить последовательность
                migration_group = migration_group.sort_values('timestamp')
                cities = migration_group['city'].tolist()
                counts = migration_group['count'].tolist()
                
                # Создаем потоки между последовательными городами
                for i in range(len(cities) - 1):
                    flows.append({
                        'source_city': cities[i],
                        'target_city': cities[i + 1],
                        'count': min(counts[i], counts[i + 1])  # Берем минимальное значение
                    })
        
        # Агрегируем потоки между одними и теми же городами
        flows_df = pd.DataFrame(flows)
        if not flows_df.empty:
            flows_df = flows_df.groupby(['source_city', 'target_city'])['count'].sum().reset_index()
            return flows_df.to_dict('records')
        return []

    def analyze_migration_flows(self, 
                              migration_data: pd.DataFrame,
                              city_coordinates: Dict[str, Tuple[float, float]]) -> Dict:
        """
        Комплексный анализ миграционных потоков
        """
        # Подготовка данных
        prepared_data = self.prepare_data(migration_data)
        
        # Поиск паттернов
        patterns = self.find_patterns(prepared_data)
        
        # Расчет миграционных потоков
        migration_flows = self.calculate_migration_flows(migration_data)
        
        # Подготовка статистики по городам
        city_stats = []
        for city, coords in city_coordinates.items():
            # Считаем количество выехавших
            emigration = sum(flow['count'] for flow in migration_flows 
                           if flow['source_city'] == city)
            
            # Считаем количество въехавших
            immigration = sum(flow['count'] for flow in migration_flows 
                           if flow['target_city'] == city)
            
            city_stats.append({
                'city': city,
                'latitude': coords[0],
                'longitude': coords[1],
                'population': 1000000,  # Примерное значение
                'emigration': int(emigration),
                'immigration': int(immigration)
            })
        
        # Формирование результатов
        results = {
            'patterns': patterns.to_dict('records'),
            'migration_flows': migration_flows,
            'city_stats': city_stats
        }
        
        return results 