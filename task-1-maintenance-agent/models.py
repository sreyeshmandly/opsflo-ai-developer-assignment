from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class MaintenanceClassification(BaseModel):
    model_config = ConfigDict(extra="forbid")

    complaint: str = Field(min_length=1)
    category: Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
    priority: Literal["Low", "Medium", "High"]
