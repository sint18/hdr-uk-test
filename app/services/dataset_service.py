import math
from typing import Any, Dict, List

from app.schemas.dataset import DatasetResponse
from app.schemas.pagination import PaginationParams, PaginatedResponse
from app.infrastructure.dataset_repository import DatasetRepository

class DatasetService:
    def __init__(self):
        self.repository = DatasetRepository()

    def _map_to_response(self, raw_dataset: Dict[str, Any]) -> DatasetResponse:
        """
        Extracts only required fields strictly according to Clean Architecture mapping.
        """
        metadata = raw_dataset.get("metadata", {})
        summary = metadata.get("summary", {})
        accessibility = metadata.get("accessibility", {})
        access = accessibility.get("access", {})

        return DatasetResponse(
            title=summary.get("title", "Unknown Title"),
            description=summary.get("description", "No description available"),
            access_service_category=access.get("accessServiceCategory", "Unknown"),
            access_rights=access.get("accessRights", "Unknown")
        )

    async def get_datasets(self, params: PaginationParams) -> PaginatedResponse[DatasetResponse]:
        """
        Business logic: orchestrates pagination logic, connects to data access, 
        and ensures strict response output validation formatting.
        """
        offset = (params.page - 1) * params.size
        limit = params.size

        # Generic repository handles data fetching and slicing offsets
        raw_data, total = await self.repository.get_paginated_datasets(offset, limit)

        # Transformation layer applying business logic models
        datasets: List[DatasetResponse] = []
        for item in raw_data:
            datasets.append(self._map_to_response(item))

        total_pages = math.ceil(total / params.size) if params.size > 0 else 0

        # Construct unified paginated schema response
        return PaginatedResponse(
            data=datasets,
            total=total,
            page=params.page,
            size=params.size,
            total_pages=total_pages
        )
