import asyncio
import os 
from dotenv import load_dotenv
import asyncpg

load_dotenv()

async def main():
    conn = await asyncpg.connect(os.environ["DATABASE_URL"])
    version = await conn.fetchval("SELECT version();")
    print("Connected! Postgres version:", version)

    has_vector = await conn.fetchval(
        "SELECT EXISTS(SELECT 1 FROM pg_extension WHERE extname = 'vector');"
    )
    print(f"\npgvector extension enabled: {has_vector}")

    await conn.close()

asyncio.run(main())