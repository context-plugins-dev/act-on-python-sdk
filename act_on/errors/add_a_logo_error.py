from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_logo400_error1 import Api1Logo400Error1
from ..models.api1_logo422_error1 import Api1Logo422Error1

AddALogoErrorBody: TypeAlias = Api1Logo400Error1 | Api1Logo422Error1 | RawError


@dataclass(frozen=True, slots=True)
class _AddALogoError:
    def map(self, status_code: int, content: bytes) -> AddALogoErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1Logo400Error1](content)
            case 422:
                return decode_json[Api1Logo422Error1](content)
            case _:
                return RawError(status_code, content)


add_a_logo_error_mapper: Final[ErrorMapper[AddALogoErrorBody]] = _AddALogoError()
