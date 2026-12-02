from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data1 import Data1, Data1Dict


class UclV2ImportDefinitionResponse(SdkBaseModel):
    data: Optional[Data1] = UNSET


class UclV2ImportDefinitionResponseDict(TypedDict):
    data: NotRequired[Data1Dict]
