from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_image404_error1 import Api1Image404Error1

DeleteAnImageErrorBody: TypeAlias = Api1Image404Error1 | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAnImageError:
    def map(self, status_code: int, content: bytes) -> DeleteAnImageErrorBody:
        match status_code:
            case 404:
                return decode_json[Api1Image404Error1](content)
            case _:
                return RawError(status_code, content)


delete_an_image_error_mapper: Final[ErrorMapper[DeleteAnImageErrorBody]] = _DeleteAnImageError()
