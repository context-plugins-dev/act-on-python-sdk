from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EteV1Email500Error1(SdkBaseModel):
    error_name: Optional[str] = Field(default=UNSET, alias="errorName")
    message: Optional[str] = UNSET


class EteV1Email500Error1Dict(TypedDict):
    error_name: NotRequired[str]
    message: NotRequired[str]
