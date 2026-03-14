import asyncio
from  data.ingestion.jolpica_client import JolpicaClient

async def main():
    client = JolpicaClient()
    data = await client.fetch("/2025/races.json")
    print(data)


asyncio.run(main())

