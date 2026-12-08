from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteUserPolicyRequest(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """The name (friendly name, not ARN) identifying the user that the policy is embedded in. This parameter allows
    (through its regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no
    spaces. You can also include any of the following characters: _+=,.@-"""

    policy_name: str = Field(alias="PolicyName")
    """The name identifying the policy document to delete. This parameter allows (through its regex pattern) a string of
    characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the
    following characters: _+=,.@-"""


class DeleteUserPolicyRequestDict(TypedDict):
    user_name: str
    policy_name: str
