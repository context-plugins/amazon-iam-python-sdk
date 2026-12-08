from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionUpdateAssumeRolePolicyRequest(SdkBaseModel):
    action: Literal["UpdateAssumeRolePolicy"] = Field(default="UpdateAssumeRolePolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    role_name: str = Field(alias="RoleName")
    """The name of the role to update with the new policy. This parameter allows (through its regex pattern) a string of
    characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the
    following characters: _+=,.@-"""

    policy_document: str = Field(alias="PolicyDocument")
    r"""The policy that grants an entity permission to assume the role. You must provide policies in JSON format in IAM.
    However, for CloudFormation templates formatted in YAML, you can provide the policy in JSON or YAML format.
    CloudFormation always converts a YAML policy to JSON format before submitting it to IAM. The regex pattern used to
    validate this parameter is a string of characters consisting of the following: Any printable ASCII character ranging
    from the space character (\u0020) through the end of the ASCII character range The printable characters in the Basic
    Latin and Latin-1 Supplement c"""


class ActionUpdateAssumeRolePolicyRequestDict(TypedDict):
    action: Literal["UpdateAssumeRolePolicy"]
    version: Literal["2010-05-08"]
    role_name: str
    policy_document: str
