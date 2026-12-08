from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sts_tag import StsTag, StsTagDict


class ActionGetWebIdentityTokenRequest(SdkBaseModel):
    action: Literal["GetWebIdentityToken"] = Field(default="GetWebIdentityToken", alias="Action")
    version: Literal["2011-06-15"] = Field(default="2011-06-15", alias="Version")
    audience: list[str] = Field(alias="Audience")
    """The intended recipient of the web identity token. This value populates the aud claim in the JWT and should
    identify the service or application that will validate and use the token. The external service should verify this
    claim to ensure the token was intended for their use."""

    duration_seconds: Optional[int] = Field(default=UNSET, alias="DurationSeconds")
    """The duration, in seconds, for which the JSON Web Token (JWT) will remain valid. The value can range from 60
    seconds (1 minute) to 3600 seconds (1 hour). If not specified, the default duration is 300 seconds (5 minutes). The
    token is designed to be short-lived and should be used for proof of identity, then exchanged for credentials or
    short-lived tokens in the external service."""

    signing_algorithm: str = Field(alias="SigningAlgorithm")
    """The cryptographic algorithm to use for signing the JSON Web Token (JWT). Valid values are RS256 (RSA with
    SHA-256) and ES384 (ECDSA using P-384 curve with SHA-384)."""

    tags: Optional[list[StsTag]] = Field(default=UNSET, alias="Tags")
    """An optional list of tags to include in the JSON Web Token (JWT). These tags are added as custom claims to the JWT
    and can be used by the downstream service for authorization decisions."""


class ActionGetWebIdentityTokenRequestDict(TypedDict):
    action: Literal["GetWebIdentityToken"]
    version: Literal["2011-06-15"]
    audience: list[str]
    duration_seconds: NotRequired[int]
    signing_algorithm: str
    tags: NotRequired[list[StsTagDict]]
