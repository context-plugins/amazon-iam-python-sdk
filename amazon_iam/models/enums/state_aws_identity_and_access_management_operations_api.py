from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAwsIdentityAndAccessManagementOperationsApi(str, Enum):
    """Information about the state of the credential report."""

    STARTED = "STARTED"
    INPROGRESS = "INPROGRESS"
    COMPLETE = "COMPLETE"

    __str__ = str.__str__


StateAwsIdentityAndAccessManagementOperationsApiOrStr: TypeAlias = Annotated[
    StateAwsIdentityAndAccessManagementOperationsApi | str,
    open_enum_validator(StateAwsIdentityAndAccessManagementOperationsApi),
]
