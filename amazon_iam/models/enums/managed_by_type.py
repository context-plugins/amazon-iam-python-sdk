from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedByType(str, Enum):
    """Indicates that the role template is managed by an Amazon Web Services service."""

    SERVICE = "Service"

    __str__ = str.__str__


ManagedByTypeOrStr: TypeAlias = Annotated[ManagedByType | str, open_enum_validator(ManagedByType)]
