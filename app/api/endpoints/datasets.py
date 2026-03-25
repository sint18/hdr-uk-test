from fastapi import APIRouter, Depends
from app.schemas.pagination import PaginationParams, PaginatedResponse
from app.schemas.dataset import DatasetResponse
from app.services.dataset_service import DatasetService

router = APIRouter()

def get_dataset_service() -> DatasetService:
    return DatasetService()

@router.get("/datasets", response_model=PaginatedResponse[DatasetResponse])
async def list_datasets(
    params: PaginationParams = Depends(),
    service: DatasetService = Depends(get_dataset_service)
):
    """
    Retrieve a paginated list of datasets.
    """
    return await service.get_datasets(params)
