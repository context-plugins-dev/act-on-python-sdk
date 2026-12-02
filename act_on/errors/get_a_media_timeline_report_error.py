from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_media_report_timeline400_error1 import Api1MediaReportTimeline400Error1

GetAMediaTimelineReportErrorBody: TypeAlias = Api1MediaReportTimeline400Error1 | RawError


@dataclass(frozen=True, slots=True)
class _GetAMediaTimelineReportError:
    def map(self, status_code: int, content: bytes) -> GetAMediaTimelineReportErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1MediaReportTimeline400Error1](content)
            case _:
                return RawError(status_code, content)


get_a_media_timeline_report_error_mapper: Final[
    ErrorMapper[GetAMediaTimelineReportErrorBody]
] = _GetAMediaTimelineReportError()
