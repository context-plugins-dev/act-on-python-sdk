from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_media_report400_error1 import Api1MediaReport400Error1

GetMediaReportErrorBody: TypeAlias = Api1MediaReport400Error1 | RawError


@dataclass(frozen=True, slots=True)
class _GetMediaReportError:
    def map(self, status_code: int, content: bytes) -> GetMediaReportErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1MediaReport400Error1](content)
            case _:
                return RawError(status_code, content)


get_media_report_error_mapper: Final[ErrorMapper[GetMediaReportErrorBody]] = _GetMediaReportError()
