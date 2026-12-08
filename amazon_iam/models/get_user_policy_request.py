from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetUserPolicyRequest(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """The name of the user who the policy is associated with. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy document to get. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""


class GetUserPolicyRequestDict(TypedDict):
    user_name: str
    policy_name: str
