from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class Credentials(SdkBaseModel):
    access_key_id: str = Field(alias="AccessKeyId")
    """The access key ID that identifies the temporary security credentials."""

    secret_access_key: str = Field(alias="SecretAccessKey")
    """The secret access key that can be used to sign requests."""

    session_token: str = Field(alias="SessionToken")
    """The token that users must pass to the service API to use the temporary credentials."""

    expiration: RFC3339DateTime = Field(alias="Expiration")
    """The date on which the current credentials expire."""


class CredentialsDict(TypedDict):
    access_key_id: str
    secret_access_key: str
    session_token: str
    expiration: RFC3339DateTime
