import httpx
import asyncio
from typing import List, Dict, Any, Tuple

DATASET_URL = "https://raw.githubusercontent.com/HDRUK/hackathon-entity-linkage/refs/heads/dev/fe-implement/app/data/all_datasets.json"

class DatasetRepository:
    _cache: List[Dict[str, Any]] = []
    _lock = asyncio.Lock()

    @classmethod
    async def fetch_all_data(cls) -> List[Dict[str, Any]]:
        """
        Fetches metadata from remote JSON URL.
        Implemented generically, caches data in memory across requests.
        """
        async with cls._lock:
            if not cls._cache:
                async with httpx.AsyncClient() as client:
                    response = await client.get(DATASET_URL)
                    response.raise_for_status()
                    cls._cache = response.json()
            return cls._cache

    async def get_paginated_datasets(self, offset: int, limit: int) -> Tuple[List[Dict[str, Any]], int]:
        """
        Returns a generic slice of raw datasets and the total count.
        """
        data = await self.fetch_all_data()
        total = len(data)
        
        # Slicing the data array generically
        start = offset
        end = offset + limit
        paginated_data = data[start:end]
        
        return paginated_data, total
