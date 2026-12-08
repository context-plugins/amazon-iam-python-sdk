from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.global_endpoint_token_version import GlobalEndpointTokenVersionOrStr


class ActionSetSecurityTokenServicePreferencesRequest(SdkBaseModel):
    action: Literal["SetSecurityTokenServicePreferences"] = Field(
        default="SetSecurityTokenServicePreferences", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    global_endpoint_token_version: GlobalEndpointTokenVersionOrStr = Field(alias="GlobalEndpointTokenVersion")
    """The version of the global endpoint token. Version 1 tokens are valid only in Amazon Web Services Regions that are
    available by default. These tokens do not work in manually enabled Regions, such as Asia Pacific (Hong Kong).
    Version 2 tokens are valid in all Regions. However, version 2 tokens are longer and might affect systems where you
    temporarily store tokens. For information, see Activating and deactivating STS in an Amazon Web Services Region in
    the IAM User Guide."""


class ActionSetSecurityTokenServicePreferencesRequestDict(TypedDict):
    action: Literal["SetSecurityTokenServicePreferences"]
    version: Literal["2010-05-08"]
    global_endpoint_token_version: GlobalEndpointTokenVersionOrStr
