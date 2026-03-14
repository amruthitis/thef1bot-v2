from data.ingestion.base_client import BaseClient

class OpenWeatherClient(BaseClient):
    def __init__(self):
        super().__init__(base_url = "https://api.openweathermap.org/data/2.5")

    async def fetch(self,endpoint :str,params: dict) -> dict:
        return await self._get(endpoint,params)