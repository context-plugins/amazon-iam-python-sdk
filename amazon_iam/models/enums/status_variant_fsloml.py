from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantFsloml(str, Enum):
    """The status to be assigned to the service-specific credential."""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    EXPIRED = "Expired"

    __str__ = str.__str__


StatusVariantFslomlOrStr: TypeAlias = Annotated[StatusVariantFsloml | str, open_enum_validator(StatusVariantFsloml)]
