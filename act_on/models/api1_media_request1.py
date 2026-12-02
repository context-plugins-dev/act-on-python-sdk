from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, FileResponse, Optional, SdkBaseModel


class Api1MediaRequest1(SdkBaseModel):
    name: Optional[str] = UNSET
    """Specify a name for the file (Must not contain slashes)"""

    file: Optional[FileResponse] = UNSET
    """Valid media types: zip, doc, docx, xls, xlsx, ppt, pptx, pps, ppsx, txt, vcs, ics, dwg, rfa."""

    foldername: Optional[str] = UNSET
    """Specify the folder name you would like the media added to"""


class Api1MediaRequest1Dict(TypedDict):
    name: NotRequired[str]
    file: NotRequired[FileResponse]
    foldername: NotRequired[str]
