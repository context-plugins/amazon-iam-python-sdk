from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_descriptor_type import PolicyDescriptorType, PolicyDescriptorTypeDict


class ActionAssumeRoleWithSamlRequest(SdkBaseModel):
    action: Literal["AssumeRoleWithSAML"] = Field(default="AssumeRoleWithSAML", alias="Action")
    version: Literal["2011-06-15"] = Field(default="2011-06-15", alias="Version")
    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) of the role that the caller is assuming."""

    principal_arn: str = Field(alias="PrincipalArn")
    """The Amazon Resource Name (ARN) of the SAML provider in IAM that describes the IdP."""

    saml_assertion: str = Field(alias="SAMLAssertion")
    """The base64 encoded SAML authentication response provided by the IdP. For more information, see Configuring a
    Relying Party and Adding Claims in the IAM User Guide."""

    policy_arns: Optional[list[PolicyDescriptorType]] = Field(default=UNSET, alias="PolicyArns")
    """The Amazon Resource Names (ARNs) of the IAM managed policies that you want to use as managed session policies.
    The policies must exist in the same account as the role. This parameter is optional. You can provide up to 10
    managed policy ARNs. However, the plaintext that you use for both inline and managed session policies can't exceed
    2,048 characters. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service
    Namespaces in the Amazon Web Services General Reference. An Amazon Web Services conversion compresses the passed
    inline session policy, managed poli"""

    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """An IAM policy in JSON format that you want to use as an inline session policy. This parameter is optional.
    Passing policies to this operation returns new temporary credentials. The resulting session's permissions are the
    intersection of the role's identity-based policy and the session policies. You can use the role's temporary
    credentials in subsequent Amazon Web Services API calls to access resources in the account that owns the role. You
    cannot use session policies to grant more permissions than those allowed by the identity-based policy of the role
    that is being assumed. For more informatio"""

    duration_seconds: Optional[int] = Field(default=UNSET, alias="DurationSeconds")
    """The duration, in seconds, of the role session. Your role session lasts for the duration that you specify for the
    DurationSeconds parameter, or until the time specified in the SAML authentication response's SessionNotOnOrAfter
    value, whichever is shorter. You can provide a DurationSeconds value from 900 seconds (15 minutes) up to the maximum
    session duration setting for the role. This setting can have a value from 1 hour to 12 hours. If you specify a value
    higher than this setting, the operation fails. For example, if you specify a session duration of 12 hours, but your
    administrator set the ma"""

    minimum_session_token_size: Optional[int] = Field(default=UNSET, alias="MinimumSessionTokenSize")


class ActionAssumeRoleWithSamlRequestDict(TypedDict):
    action: Literal["AssumeRoleWithSAML"]
    version: Literal["2011-06-15"]
    role_arn: str
    principal_arn: str
    saml_assertion: str
    policy_arns: NotRequired[list[PolicyDescriptorTypeDict]]
    policy: NotRequired[str]
    duration_seconds: NotRequired[int]
    minimum_session_token_size: NotRequired[int]
