from abc import ABC, abstractmethod
from loguru import logger

class BaseClient(ABC):

    @abstractmethod
    def __init__(self, base_url: str, timeout: int = 10):
        pass

    
