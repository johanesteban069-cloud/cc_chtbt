"""Servicio de persistencia de datos"""

import json
from pathlib import Path
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)

class StorageService:
    """Maneja el almacenamiento de cierres en archivos JSON"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        logger.info(f"StorageService inicializado en: {self.data_dir}")
    
    def guardar_cierre(self, sesion) -> bool:
        """
        Guarda un cierre en archivo JSON.
        Returns: True si fue exitoso
        """
        try:
            filename = self.data_dir / f"cierres_{sesion.fecha.strftime('%Y%m')}.json"
            
            with open(filename, "a", encoding="utf-8") as f:
                json.dump(sesion.to_dict(), f, ensure_ascii=False)
                f.write("\n")
            
            logger.info(f"Cierre guardado: {sesion.cajera_nombre} - {sesion.establecimiento}")
            return True
            
        except Exception as e:
            logger.error(f"Error guardando cierre: {e}")
            return False
    
    def obtener_cierres_mes(self, año: int, mes: int) -> List[dict]:
        """Obtiene todos los cierres de un mes específico"""
        filename = self.data_dir / f"cierres_{año}{mes:02d}.json"
        
        if not filename.exists():
            return []
        
        cierres = []
        try:
            with open(filename, "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        cierres.append(json.loads(line))
        except Exception as e:
            logger.error(f"Error leyendo cierres: {e}")
        
        return cierres
    
    def obtener_cierres_cajera(self, codigo_cajera: str, año: int, mes: int) -> List[dict]:
        """Obtiene cierres de una cajera específica"""
        todos = self.obtener_cierres_mes(año, mes)
        return [c for c in todos if c.get("cajera_codigo") == codigo_cajera]
