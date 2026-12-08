from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyDescriptorType(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the IAM managed policy to use as a session policy for the role. For more
    information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon
    Web Services General Reference."""


class PolicyDescriptorTypeDict(TypedDict):
    arn: NotRequired[str]
