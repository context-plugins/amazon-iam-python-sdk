from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIdentityAndAccessManagementServiceSpecificCredentialApi(str, Enum):
    """The status of the service-specific credential. Active means that the key is valid for API calls, while Inactive
    means it is not."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    EXPIRED = "Expired"

    __str__ = str.__str__


StatusAwsIdentityAndAccessManagementServiceSpecificCredentialApiOrStr: TypeAlias = Annotated[
    StatusAwsIdentityAndAccessManagementServiceSpecificCredentialApi | str,
    open_enum_validator(StatusAwsIdentityAndAccessManagementServiceSpecificCredentialApi),
]
