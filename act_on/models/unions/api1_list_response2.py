from __future__ import annotations

from typing import TypeAlias

from ..input_file_missing import InputFileMissing, InputFileMissingDict
from ..invalid_list_in_mergespec import InvalidListInMergespec, InvalidListInMergespecDict
from ..invalid_list_in_parameter import InvalidListInParameter, InvalidListInParameterDict
from ..missing_column import MissingColumn, MissingColumnDict

Api1ListResponse2: TypeAlias = InvalidListInParameter | InvalidListInMergespec | MissingColumn | InputFileMissing

Api1ListResponse2Dict: TypeAlias = (
    InvalidListInParameterDict | InvalidListInMergespecDict | MissingColumnDict | InputFileMissingDict
)
