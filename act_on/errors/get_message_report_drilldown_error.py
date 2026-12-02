from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_message_report400_error1 import Api1MessageReport400Error1
from ..models.api1_message_report404_error1 import Api1MessageReport404Error1

GetMessageReportDrilldownErrorBody: TypeAlias = Api1MessageReport400Error1 | Api1MessageReport404Error1 | RawError


@dataclass(frozen=True, slots=True)
class _GetMessageReportDrilldownError:
    def map(self, status_code: int, content: bytes) -> GetMessageReportDrilldownErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1MessageReport400Error1](content)
            case 404:
                return decode_json[Api1MessageReport404Error1](content)
            case _:
                return RawError(status_code, content)


get_message_report_drilldown_error_mapper: Final[
    ErrorMapper[GetMessageReportDrilldownErrorBody]
] = _GetMessageReportDrilldownError()
