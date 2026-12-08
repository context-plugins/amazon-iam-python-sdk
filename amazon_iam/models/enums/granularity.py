from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Granularity(str, Enum):
    """The level of detail that you want to generate. You can specify whether you want to generate information about the
    last attempt to access services or actions. If you specify service-level granularity, this operation generates only
    service data. If you specify action-level granularity, it generates service and action data. If you don't include
    this optional parameter, the operation generates service data."""

    SERVICE_LEVEL = "SERVICE_LEVEL"
    ACTION_LEVEL = "ACTION_LEVEL"

    __str__ = str.__str__


GranularityOrStr: TypeAlias = Annotated[Granularity | str, open_enum_validator(Granularity)]
