from __future__ import annotations

from typing import TypeAlias

from ..new_custom_field import NewCustomField, NewCustomFieldDict
from ..new_standard_field import NewStandardField, NewStandardFieldDict

UclV2SchemaFieldResponse: TypeAlias = NewStandardField | NewCustomField

UclV2SchemaFieldResponseDict: TypeAlias = NewStandardFieldDict | NewCustomFieldDict
