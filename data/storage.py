import json
from pathlib import Path
from typing import Dict, List, Any
import pickle
import logging

logger = logging.getLogger(__name__)

class DataStorage:
    """Manage local data storage"""
    
    def __init__(self, base_path: str = "./data/stocks"):
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)
    
    def save_json(self, filename: str, data: Dict[str, Any]):
        """Save data as JSON"""
        file_path = self.base_path / filename
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2, default=str)
        logger.info(f"Saved JSON to {file_path}")
    
    def load_json(self, filename: str) -> Dict[str, Any]:
        """Load data from JSON"""
        file_path = self.base_path / filename
        if file_path.exists():
            with open(file_path, 'r') as f:
                return json.load(f)
        return {}
    
    def save_pickle(self, filename: str, data: Any):
        """Save data as pickle"""
        file_path = self.base_path / filename
        with open(file_path, 'wb') as f:
            pickle.dump(data, f)
        logger.info(f"Saved pickle to {file_path}")
    
    def load_pickle(self, filename: str) -> Any:
        """Load data from pickle"""
        file_path = self.base_path / filename
        if file_path.exists():
            with open(file_path, 'rb') as f:
                return pickle.load(f)
        return None
    
    def list_all_files(self) -> List[str]:
        """List all stored files"""
        return [f.name for f in self.base_path.iterdir() if f.is_file()]
    
    def delete_file(self, filename: str):
        """Delete a stored file"""
        file_path = self.base_path / filename
        if file_path.exists():
            file_path.unlink()
            logger.info(f"Deleted {file_path}")