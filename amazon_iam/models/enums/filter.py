from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Filter(str, Enum):
    USER = "User"
    ROLE = "Role"
    GROUP = "Group"
    LOCAL_MANAGED_POLICY = "LocalManagedPolicy"
    AWS_MANAGED_POLICY = "AWSManagedPolicy"

    __str__ = str.__str__


FilterOrStr: TypeAlias = Annotated[Filter | str, open_enum_validator(Filter)]
