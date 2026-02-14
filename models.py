from typing import Optional
from pydantic import BaseModel


class InspectionData(BaseModel):
    area_type: Optional[str] = None
    visible_cracks: Optional[bool] = None
    surface_damage: Optional[bool] = None


class ThermalData(BaseModel):
    moisture_level: Optional[str] = None
    cold_spots: Optional[bool] = None


class LeadInput(BaseModel):
    customer_message: str
    inspection_data: Optional[InspectionData] = None
    thermal_data: Optional[ThermalData] = None
