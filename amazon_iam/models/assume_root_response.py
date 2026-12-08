from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credentials import Credentials, CredentialsDict


class AssumeRootResponse(SdkBaseModel):
    credentials: Optional[Credentials] = Field(default=UNSET, alias="Credentials")
    source_identity: Optional[str] = Field(default=UNSET, alias="SourceIdentity")
    """The source identity specified by the principal that is calling the AssumeRoot operation. You can use the
    aws:SourceIdentity condition key to control access based on the value of source identity. For more information about
    using source identity, see Monitor and control actions taken with assumed roles in the IAM User Guide. The regex
    used to validate this parameter is a string of characters consisting of upper- and lower-case alphanumeric
    characters with no spaces. You can also include underscores or any of the following characters: =,.@-"""

    session_token_utilization: Optional[int] = Field(default=UNSET, alias="SessionTokenUtilization")
    session_token_size: Optional[int] = Field(default=UNSET, alias="SessionTokenSize")


class AssumeRootResponseDict(TypedDict):
    credentials: NotRequired[CredentialsDict]
    source_identity: NotRequired[str]
    session_token_utilization: NotRequired[int]
    session_token_size: NotRequired[int]
