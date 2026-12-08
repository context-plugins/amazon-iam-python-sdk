from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.global_endpoint_token_version import GlobalEndpointTokenVersionOrStr


class SetSecurityTokenServicePreferencesRequest(SdkBaseModel):
    global_endpoint_token_version: GlobalEndpointTokenVersionOrStr = Field(alias="GlobalEndpointTokenVersion")
    """The version of the global endpoint token. Version 1 tokens are valid only in Amazon Web Services Regions that are
    available by default. These tokens do not work in manually enabled Regions, such as Asia Pacific (Hong Kong).
    Version 2 tokens are valid in all Regions. However, version 2 tokens are longer and might affect systems where you
    temporarily store tokens. For information, see Activating and deactivating STS in an Amazon Web Services Region in
    the IAM User Guide."""


class SetSecurityTokenServicePreferencesRequestDict(TypedDict):
    global_endpoint_token_version: GlobalEndpointTokenVersionOrStr
