from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition import Condition, ConditionDict
from .enums.type3 import Type3OrStr


class Expression(SdkBaseModel):
    type_: Optional[Type3OrStr] = Field(default=UNSET, alias="type")
    id: Optional[str] = UNSET
    field: Optional[str] = UNSET
    condition: Optional[Condition] = UNSET


class ExpressionDict(TypedDict):
    type_: NotRequired[Type3OrStr]
    id: NotRequired[str]
    field: NotRequired[str]
    condition: NotRequired[ConditionDict]
