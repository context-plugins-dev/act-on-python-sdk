from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _RemoveContactsFromDirectSelectSegmentByExternalIdError:
    def map(self, status_code: int, content: bytes) -> RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody:
        match status_code:
            case 400 | 415 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


remove_contacts_from_direct_select_segment_by_external_id_error_mapper: Final[
    ErrorMapper[RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody]
] = _RemoveContactsFromDirectSelectSegmentByExternalIdError()
