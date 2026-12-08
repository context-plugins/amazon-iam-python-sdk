from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_tpbctm import StatusVariantTpbctmOrStr


class ActionUpdateSigningCertificateRequest(SdkBaseModel):
    action: Literal["UpdateSigningCertificate"] = Field(default="UpdateSigningCertificate", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the IAM user the signing certificate belongs to. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""

    certificate_id: str = Field(alias="CertificateId")
    """The ID of the signing certificate you want to update. This parameter allows (through its regex pattern) a string
    of characters that can consist of any upper or lowercased letter or digit."""

    status: StatusVariantTpbctmOrStr = Field(alias="Status")
    """The status you want to assign to the certificate. Active means that the certificate can be used for programmatic
    calls to Amazon Web Services Inactive means that the certificate cannot be used."""


class ActionUpdateSigningCertificateRequestDict(TypedDict):
    action: Literal["UpdateSigningCertificate"]
    version: Literal["2010-05-08"]
    user_name: NotRequired[str]
    certificate_id: str
    status: StatusVariantTpbctmOrStr
