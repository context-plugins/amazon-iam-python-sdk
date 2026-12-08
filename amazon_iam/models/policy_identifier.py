from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy_type_policy_identifier import PolicyTypePolicyIdentifierOrStr
from .inline_policy_identifier_type import InlinePolicyIdentifierType, InlinePolicyIdentifierTypeDict


class PolicyIdentifier(SdkBaseModel):
    """Exactly one member is set."""

    policy_type: Optional[PolicyTypePolicyIdentifierOrStr] = Field(default=UNSET, alias="PolicyType")
    """The policy type to identify. All policies of the specified type are matched."""

    policy_arn: Optional[str] = Field(default=UNSET, alias="PolicyArn")
    """The Amazon Resource Name (ARN) of an Amazon Web Services managed policy or a customer managed policy that is
    attached to an IAM user, group, or role. Wildcard characters are supported in the resource name portion of the ARN
    to match multiple managed policies: use at most one * (matches any sequence of characters, including none), and any
    number of ? (each matches exactly one character). For more information about ARNs, see Amazon Resource Names (ARNs)
    in the Amazon Web Services General Reference."""

    inline_policy_identifier: Optional[InlinePolicyIdentifierType] = Field(
        default=UNSET, alias="InlinePolicyIdentifier"
    )


class PolicyIdentifierDict(TypedDict):
    policy_type: NotRequired[PolicyTypePolicyIdentifierOrStr]
    policy_arn: NotRequired[str]
    inline_policy_identifier: NotRequired[InlinePolicyIdentifierTypeDict]
