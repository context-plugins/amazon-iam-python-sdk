from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionUpdateRoleRequest(SdkBaseModel):
    action: Literal["UpdateRole"] = Field(default="UpdateRole", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    role_name: str = Field(alias="RoleName")
    """The name of the role that you want to modify."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The new description that you want to apply to the specified role."""

    max_session_duration: Optional[int] = Field(default=UNSET, alias="MaxSessionDuration")
    """The maximum session duration (in seconds) that you want to set for the specified role. If you do not specify a
    value for this setting, the default value of one hour is applied. This setting can have a value from 1 hour to 12
    hours. Anyone who assumes the role from the CLI or API can use the DurationSeconds API parameter or the
    duration-seconds CLI parameter to request a longer session. The MaxSessionDuration setting determines the maximum
    duration that can be requested using the DurationSeconds parameter. If users don't specify a value for the
    DurationSeconds parameter, their security credenti"""


class ActionUpdateRoleRequestDict(TypedDict):
    action: Literal["UpdateRole"]
    version: Literal["2010-05-08"]
    role_name: str
    description: NotRequired[str]
    max_session_duration: NotRequired[int]
