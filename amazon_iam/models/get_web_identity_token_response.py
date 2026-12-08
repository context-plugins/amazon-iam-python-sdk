from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetWebIdentityTokenResponse(SdkBaseModel):
    web_identity_token: Optional[str] = Field(default=UNSET, alias="WebIdentityToken")
    """A signed JSON Web Token (JWT) that represents the caller's Amazon Web Services identity. The token contains
    standard JWT claims such as subject, audience, expiration time, and additional identity attributes added by STS as
    custom claims. You can also add your own custom claims to the token by passing tags as request parameters to the
    GetWebIdentityToken API. The token is signed using the specified signing algorithm and can be verified using the
    verification keys available at the issuer's JWKS endpoint."""

    expiration: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Expiration")
    """The date and time when the web identity token expires, in UTC. The expiration is determined by adding the
    DurationSeconds value to the time the token was issued. After this time, the token should no longer be considered
    valid."""


class GetWebIdentityTokenResponseDict(TypedDict):
    web_identity_token: NotRequired[str]
    expiration: NotRequired[RFC3339DateTime]
