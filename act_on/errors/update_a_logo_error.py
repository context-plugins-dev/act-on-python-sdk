from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_logo400_error1 import Api1Logo400Error1

UpdateALogoErrorBody: TypeAlias = Api1Logo400Error1 | RawError


@dataclass(frozen=True, slots=True)
class _UpdateALogoError:
    def map(self, status_code: int, content: bytes) -> UpdateALogoErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1Logo400Error1](content)
            case _:
                return RawError(status_code, content)


update_a_logo_error_mapper: Final[ErrorMapper[UpdateALogoErrorBody]] = _UpdateALogoError()
