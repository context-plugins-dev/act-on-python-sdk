from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1LogoResponse1(SdkBaseModel):
    status: Optional[str] = UNSET
    message: Optional[str] = UNSET
    id: Optional[str] = UNSET


class Api1LogoResponse1Dict(TypedDict):
    status: NotRequired[str]
    message: NotRequired[str]
    id: NotRequired[str]
