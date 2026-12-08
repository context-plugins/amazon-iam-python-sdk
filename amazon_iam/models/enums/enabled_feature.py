from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnabledFeature(str, Enum):
    ROOT_CREDENTIALS_MANAGEMENT = "RootCredentialsManagement"
    ROOT_SESSIONS = "RootSessions"

    __str__ = str.__str__


EnabledFeatureOrStr: TypeAlias = Annotated[EnabledFeature | str, open_enum_validator(EnabledFeature)]
