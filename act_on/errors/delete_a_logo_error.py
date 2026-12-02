from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_logo404_error1 import Api1Logo404Error1

DeleteALogoErrorBody: TypeAlias = Api1Logo404Error1 | RawError


@dataclass(frozen=True, slots=True)
class _DeleteALogoError:
    def map(self, status_code: int, content: bytes) -> DeleteALogoErrorBody:
        match status_code:
            case 404:
                return decode_json[Api1Logo404Error1](content)
            case _:
                return RawError(status_code, content)


delete_a_logo_error_mapper: Final[ErrorMapper[DeleteALogoErrorBody]] = _DeleteALogoError()
