from __future__ import annotations

from typing import TypeAlias

from ..invalid_template400 import InvalidTemplate400, InvalidTemplate400Dict
from ..suppressed400 import Suppressed400, Suppressed400Dict

EteV1EmailResponse1: TypeAlias = InvalidTemplate400 | Suppressed400

EteV1EmailResponse1Dict: TypeAlias = InvalidTemplate400Dict | Suppressed400Dict
