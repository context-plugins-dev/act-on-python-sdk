from __future__ import annotations

from typing import TypeAlias

from ..job_pending import JobPending, JobPendingDict
from ..job_running import JobRunning, JobRunningDict
from ..successful_response import SuccessfulResponse, SuccessfulResponseDict

Api1ListStatusResponse: TypeAlias = SuccessfulResponse | JobRunning | JobPending

Api1ListStatusResponseDict: TypeAlias = SuccessfulResponseDict | JobRunningDict | JobPendingDict
