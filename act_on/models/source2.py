from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Source2(SdkBaseModel):
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    parent_id: Optional[str] = Field(default=UNSET, alias="parentId")
    filter: Optional[Any] = UNSET


class Source2Dict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[str]
    parent_id: NotRequired[str]
    filter: NotRequired[Any]
