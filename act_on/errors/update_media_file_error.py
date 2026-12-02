from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_media400_error1 import Api1Media400Error1

UpdateMediaFileErrorBody: TypeAlias = Api1Media400Error1 | RawError


@dataclass(frozen=True, slots=True)
class _UpdateMediaFileError:
    def map(self, status_code: int, content: bytes) -> UpdateMediaFileErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1Media400Error1](content)
            case _:
                return RawError(status_code, content)


update_media_file_error_mapper: Final[ErrorMapper[UpdateMediaFileErrorBody]] = _UpdateMediaFileError()
