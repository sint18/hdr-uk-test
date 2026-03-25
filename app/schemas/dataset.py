from pydantic import BaseModel, ConfigDict, Field

class DatasetResponse(BaseModel):
    """
    Response model for Dataset metadata as required by the technical test.
    Only exposes specific fields.
    """
    title: str = Field(..., description="The name of the dataset")
    description: str = Field(..., description="A brief summary of the dataset's content")
    access_service_category: str = Field(..., description="The category of service used to access the data", alias="accessServiceCategory")
    access_rights: str = Field(..., description="A direct link to the access rights documentation", alias="accessRights")

    # This allows population from dictionaries that use either the snake_case attribute 
    # or the alias (camelCase).
    model_config = ConfigDict(populate_by_name=True)
