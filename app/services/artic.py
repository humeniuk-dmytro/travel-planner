import httpx

BASE = "https://api.artic.edu/api/v1"


async def get_artwork(external_id: int) -> dict | None:
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE}/artworks/{external_id}")
        if r.status_code == 200:
            return r.json()["data"]
        return None
