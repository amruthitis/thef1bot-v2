from data.ingestion.base_client import BaseClient


class JolpicaClient(BaseClient):
    def __init__(self):
        super().__init__(base_url = "https://api.jolpi.ca/ergast/f1")
    
    async def fetch(self, endpoint :str, params = None) -> dict:
        return await self._get(endpoint,params)
    

    
    
    
