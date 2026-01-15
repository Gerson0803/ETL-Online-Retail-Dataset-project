"""
Pruebas unitarias para el módulo de transformación ETL
"""

import pandas as pd
import pytest
from etl.transform.elimination import (
    delete_negative_quantity,
    delete_negative_unit,
    delete_duplicates
)

class TestDataCleaning:
    """Pruebas para funciones de limpieza de datos"""
    
    def test_delete_negative_quantity(self):
        """Test: Eliminar filas con Quantity <= 0"""
        data = {
            'Quantity': [5, -2, 0, 3, -1],
            'UnitPrice': [10, 15, 20, 25, 30]
        }
        df = pd.DataFrame(data)

        result = delete_negative_quantity(df)
        
        
        assert len(result) == 2  # Solo quedan Quantity > 0
        assert all(result['Quantity'] > 0)
        assert list(result['Quantity']) == [5, 3]
    
    def test_delete_negative_unit(self):
        data = {
            'Quantity': [1, 2, 3, 4, 5],
            'UnitPrice': [10, -5, 0, 20, -1]
        }
        df = pd.DataFrame(data)
        
        result = delete_negative_unit(df)
        
        assert len(result) == 2  # Solo quedan UnitPrice > 0
        assert all(result['UnitPrice'] > 0)
        assert list(result['UnitPrice']) == [10, 20]
    
    def test_delete_duplicates(self):
        """Test: Eliminar filas duplicadas"""
        data = {
            'InvoiceNo': ['A', 'B', 'A', 'C', 'B'],
            'Quantity': [1, 2, 1, 3, 2],  # Filas 0 y 2 son iguales, 1 y 4 son iguales
            'UnitPrice': [10, 20, 10, 30, 20]
        }
        df = pd.DataFrame(data)
        
        result = delete_duplicates(df)
        
        
        assert len(result) == 3
        assert len(result['InvoiceNo'].unique()) == 3

if __name__ == "__main__":
    pytest.main([__file__, "-v"])