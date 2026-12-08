from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FederatedUser(SdkBaseModel):
    federated_user_id: str = Field(alias="FederatedUserId")
    """The string that identifies the federated user associated with the credentials, similar to the unique ID of an IAM
    user."""

    arn: str = Field(alias="Arn")
    """The ARN that specifies the federated user that is associated with the credentials. For more information about
    ARNs and how to use them in policies, see IAM Identifiers in the IAM User Guide."""


class FederatedUserDict(TypedDict):
    federated_user_id: str
    arn: str
