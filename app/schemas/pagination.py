from typing import Generic, TypeVar, List
from pydantic import BaseModel, ConfigDict, Field

T = TypeVar('T')

class PaginationParams(BaseModel):
    """
    Pagination inputs for list endpoints.
    Can be used as a FastAPI dependency.
    """
    page: int = Field(1, ge=1, description="Page number")
    size: int = Field(10, ge=1, le=100, description="Items per page")

class PaginatedResponse(BaseModel, Generic[T]):
    """
    Generic paginated response structure.
    """
    data: List[T]
    total: int
    page: int
    size: int
    total_pages: int
    
    model_config = ConfigDict(from_attributes=True)
