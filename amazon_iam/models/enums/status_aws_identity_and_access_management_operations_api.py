from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIdentityAndAccessManagementOperationsApi(str, Enum):
    """The status of the deletion."""

    SUCCEEDED = "SUCCEEDED"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    NOT_STARTED = "NOT_STARTED"

    __str__ = str.__str__


StatusAwsIdentityAndAccessManagementOperationsApiOrStr: TypeAlias = Annotated[
    StatusAwsIdentityAndAccessManagementOperationsApi | str,
    open_enum_validator(StatusAwsIdentityAndAccessManagementOperationsApi),
]
