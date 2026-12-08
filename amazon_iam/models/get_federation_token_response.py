from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credentials import Credentials, CredentialsDict
from .federated_user import FederatedUser, FederatedUserDict


class GetFederationTokenResponse(SdkBaseModel):
    credentials: Optional[Credentials] = Field(default=UNSET, alias="Credentials")
    federated_user: Optional[FederatedUser] = Field(default=UNSET, alias="FederatedUser")
    packed_policy_size: Optional[int] = Field(default=UNSET, alias="PackedPolicySize")
    """A percentage value that indicates the packed size of the session policies and session tags combined passed in the
    request. The request fails if the packed size is greater than 100 percent, which means the policies and tags
    exceeded the allowed space."""

    session_token_utilization: Optional[int] = Field(default=UNSET, alias="SessionTokenUtilization")
    session_token_size: Optional[int] = Field(default=UNSET, alias="SessionTokenSize")


class GetFederationTokenResponseDict(TypedDict):
    credentials: NotRequired[CredentialsDict]
    federated_user: NotRequired[FederatedUserDict]
    packed_policy_size: NotRequired[int]
    session_token_utilization: NotRequired[int]
    session_token_size: NotRequired[int]
