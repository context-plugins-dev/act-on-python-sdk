from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.ete_v1_email500_error1 import EteV1Email500Error1
from ..models.unions.ete_v1_email_response1 import EteV1EmailResponse1

EteRequestErrorBody: TypeAlias = EteV1EmailResponse1 | EteV1Email500Error1 | RawError


@dataclass(frozen=True, slots=True)
class _EteRequestError:
    def map(self, status_code: int, content: bytes) -> EteRequestErrorBody:
        match status_code:
            case 400:
                return decode_json[EteV1EmailResponse1](content)
            case 500:
                return decode_json[EteV1Email500Error1](content)
            case _:
                return RawError(status_code, content)


ete_request_error_mapper: Final[ErrorMapper[EteRequestErrorBody]] = _EteRequestError()
