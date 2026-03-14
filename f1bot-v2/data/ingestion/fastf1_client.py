import fastf1
from data.ingestion.base_client import BaseClient


class FastF1Client(BaseClient):
    def __init__(self,cache_path :str = "./cache"):
        super().__init__(base_url="")
        fastf1.Cache.enable_cache(cache_path)

    async def fetch(self,year :int, round :int, session_type :str):
        session = fastf1.get_session(year, round, session_type)
        session.load()
        return session
    


