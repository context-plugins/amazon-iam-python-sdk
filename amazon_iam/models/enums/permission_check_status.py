from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PermissionCheckStatus(str, Enum):
    """The status of the permission check for the delegation request. This value indicates the status of the process to
    check whether the caller has sufficient permissions to cover the requested actions in the delegation request. Since
    this is an asynchronous process, there are three potential values: IN_PROGRESS : The permission check process has
    started. COMPLETED : The permission check process has completed. The PermissionCheckResult will include the result.
    FAILED : The permission check process has failed."""

    COMPLETE = "COMPLETE"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"

    __str__ = str.__str__


PermissionCheckStatusOrStr: TypeAlias = Annotated[
    PermissionCheckStatus | str, open_enum_validator(PermissionCheckStatus)
]
