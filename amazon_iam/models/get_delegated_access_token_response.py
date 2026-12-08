from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credentials import Credentials, CredentialsDict


class GetDelegatedAccessTokenResponse(SdkBaseModel):
    credentials: Optional[Credentials] = Field(default=UNSET, alias="Credentials")
    packed_policy_size: Optional[int] = Field(default=UNSET, alias="PackedPolicySize")
    """The percentage of the maximum policy size that is used by the session policy. The policy size is calculated as
    the sum of all the session policies and permission boundaries attached to the session. If the packed size exceeds
    100%, the request fails."""

    assumed_principal: Optional[str] = Field(default=UNSET, alias="AssumedPrincipal")
    """The Amazon Resource Name (ARN) of the principal that was assumed when obtaining the delegated access token. This
    ARN identifies the IAM entity whose permissions are granted by the temporary credentials."""


class GetDelegatedAccessTokenResponseDict(TypedDict):
    credentials: NotRequired[CredentialsDict]
    packed_policy_size: NotRequired[int]
    assumed_principal: NotRequired[str]
