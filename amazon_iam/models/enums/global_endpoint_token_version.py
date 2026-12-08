from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GlobalEndpointTokenVersion(str, Enum):
    """The version of the global endpoint token. Version 1 tokens are valid only in Amazon Web Services Regions that are
    available by default. These tokens do not work in manually enabled Regions, such as Asia Pacific (Hong Kong).
    Version 2 tokens are valid in all Regions. However, version 2 tokens are longer and might affect systems where you
    temporarily store tokens. For information, see Activating and deactivating STS in an Amazon Web Services Region in
    the IAM User Guide."""

    V1_TOKEN = "v1Token"
    V2_TOKEN = "v2Token"

    __str__ = str.__str__


GlobalEndpointTokenVersionOrStr: TypeAlias = Annotated[
    GlobalEndpointTokenVersion | str, open_enum_validator(GlobalEndpointTokenVersion)
]
