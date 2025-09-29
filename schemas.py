from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Items(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    date: Optional[datetime.date]=None


class ReadItems(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    date: Optional[datetime.date]=None
    class Config:
        from_attributes = True




class PostItems(BaseModel):
    name: Optional[str]=None
    description: Optional[str]=None
    date: Optional[Any]=None

    class Config:
        from_attributes = True



class PutItemsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    date: Optional[Any]=None

    class Config:
        from_attributes = True

