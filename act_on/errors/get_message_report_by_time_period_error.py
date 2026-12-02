from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_message_report400_error1 import Api1MessageReport400Error1

GetMessageReportByTimePeriodErrorBody: TypeAlias = Api1MessageReport400Error1 | RawError


@dataclass(frozen=True, slots=True)
class _GetMessageReportByTimePeriodError:
    def map(self, status_code: int, content: bytes) -> GetMessageReportByTimePeriodErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1MessageReport400Error1](content)
            case _:
                return RawError(status_code, content)


get_message_report_by_time_period_error_mapper: Final[
    ErrorMapper[GetMessageReportByTimePeriodErrorBody]
] = _GetMessageReportByTimePeriodError()
