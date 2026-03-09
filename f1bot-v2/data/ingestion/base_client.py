from abc import ABC, abstractmethod
from loguru import logger
import httpx

"""
1) Created a abstract class called Baseclass which all other subclasses must Overwrite for cleaner code and functionality.

2) __init__ -> Every method needs to get its basics parameters.
    {
        base_url : the api we are fetching the data from
        timeout : function calls will automatically teriminate if api dont respond in the given time
    }

3) _get -> this helps in making the HTTP requests by the methods. Every client will call this while fetching data
    {
        endpoint -> endpoint of the url where we getting the data from exactly
        params -> pramerter that we have to pass through the url
    }

4) fetch() -> it acts as interface for fetching the data. It uses _get() internally.
            _get makes https requests


"""


class BaseClient(ABC):

    
    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url
        self.timeout = timeout
        self.logger = logger
        self.client = httpx.AsyncClient(timeout=self.timeout)

    async def _get(self, endpoint :str, params: dict = None) -> dict:
        url = self.base_url + endpoint
        try:
            response = await self.client.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except httpx.TimeoutException:
            self.logger.error(f"Timeout hitting {url}")
            raise
        except httpx.HTTPStatusError as e:
            self.logger.error(f"HTTP error {e.response.status_code} for url")
            raise
    
    @abstractmethod
    async def fetch(self,endpoint:str, params :dict = None) -> dict:
        pass

    
    

        



    
    
    
    

    


        

