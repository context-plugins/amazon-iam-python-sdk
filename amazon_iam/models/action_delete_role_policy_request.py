from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteRolePolicyRequest(SdkBaseModel):
    action: Literal["DeleteRolePolicy"] = Field(default="DeleteRolePolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    role_name: str = Field(alias="RoleName")
    """The name (friendly name, not ARN) identifying the role that the policy is embedded in. This parameter allows
    (through its regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no
    spaces. You can also include any of the following characters: _+=,.@-"""

    policy_name: str = Field(alias="PolicyName")
    """The name of the inline policy to delete from the specified IAM role. This parameter allows (through its regex
    pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can
    also include any of the following characters: _+=,.@-"""


class ActionDeleteRolePolicyRequestDict(TypedDict):
    action: Literal["DeleteRolePolicy"]
    version: Literal["2010-05-08"]
    role_name: str
    policy_name: str
