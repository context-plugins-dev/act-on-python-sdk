from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type2(str, Enum):
    """See "What's Next" for information on segmentation types."""

    DIRECT_SELECT = "DIRECT_SELECT"
    QUERY = "QUERY"
    SEARCH = "SEARCH"

    __str__ = str.__str__


Type2OrStr: TypeAlias = Annotated[Type2 | str, open_enum_validator(Type2)]
