from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_media_report_views400_error1 import Api1MediaReportViews400Error1

GetAMediaViewReportErrorBody: TypeAlias = Api1MediaReportViews400Error1 | RawError


@dataclass(frozen=True, slots=True)
class _GetAMediaViewReportError:
    def map(self, status_code: int, content: bytes) -> GetAMediaViewReportErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1MediaReportViews400Error1](content)
            case _:
                return RawError(status_code, content)


get_a_media_view_report_error_mapper: Final[ErrorMapper[GetAMediaViewReportErrorBody]] = _GetAMediaViewReportError()
