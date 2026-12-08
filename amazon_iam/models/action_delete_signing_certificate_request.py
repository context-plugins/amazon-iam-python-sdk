from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteSigningCertificateRequest(SdkBaseModel):
    action: Literal["DeleteSigningCertificate"] = Field(default="DeleteSigningCertificate", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the user the signing certificate belongs to. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""

    certificate_id: str = Field(alias="CertificateId")
    """The ID of the signing certificate to delete. The format of this parameter, as described by its regex pattern, is
    a string of characters that can be upper- or lower-cased letters or digits."""


class ActionDeleteSigningCertificateRequestDict(TypedDict):
    action: Literal["DeleteSigningCertificate"]
    version: Literal["2010-05-08"]
    user_name: NotRequired[str]
    certificate_id: str
