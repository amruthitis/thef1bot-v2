import asyncio
from data.ingestion.openweather_client import OpenWeatherClient
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('OPENWEATHER_API_KEY')

async def main():
    client = OpenWeatherClient()
    data = await client.fetch("/weather", params={
        "q" : "Tokyo",
        "appid" : api_key,
        "units" : "metric"
    })
    print(data)

asyncio.run(main())


