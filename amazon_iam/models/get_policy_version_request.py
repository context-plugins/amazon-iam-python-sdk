from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPolicyVersionRequest(SdkBaseModel):
    policy_arn: str = Field(alias="PolicyArn")
    """The Amazon Resource Name (ARN) of the managed policy that you want information about. For more information about
    ARNs, see Amazon Resource Names (ARNs) in the Amazon Web Services General Reference."""

    version_id: str = Field(alias="VersionId")
    """Identifies the policy version to retrieve. This parameter allows (through its regex pattern) a string of
    characters that consists of the lowercase letter 'v' followed by one or two digits, and optionally followed by a
    period '.' and a string of letters and digits."""


class GetPolicyVersionRequestDict(TypedDict):
    policy_arn: str
    version_id: str
