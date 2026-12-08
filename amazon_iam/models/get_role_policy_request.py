from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRolePolicyRequest(SdkBaseModel):
    role_name: str = Field(alias="RoleName")
    """The name of the role associated with the policy. This parameter allows (through its regex pattern) a string of
    characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the
    following characters: _+=,.@-"""

    policy_name: str = Field(alias="PolicyName")
    """The name of the policy document to get. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""


class GetRolePolicyRequestDict(TypedDict):
    role_name: str
    policy_name: str
