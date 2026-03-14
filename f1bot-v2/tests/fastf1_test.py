import asyncio
from data.ingestion.fastf1_client import FastF1Client

async def main():
    client = FastF1Client()
    data = await client.fetch(2026,1,"Q")
    print(data)

asyncio.run(main())
