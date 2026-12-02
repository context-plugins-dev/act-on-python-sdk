from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UclV2SegmentRequest1(SdkBaseModel):
    filter: Optional[Any] = UNSET
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    parent_id: Optional[str] = Field(default=UNSET, alias="parentId")
    type_: Optional[str] = Field(default=UNSET, alias="type")


class UclV2SegmentRequest1Dict(TypedDict):
    filter: NotRequired[Any]
    id: NotRequired[str]
    name: NotRequired[str]
    parent_id: NotRequired[str]
    type_: NotRequired[str]
