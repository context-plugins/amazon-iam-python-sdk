from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .signing_certificate import SigningCertificate, SigningCertificateDict


class UploadSigningCertificateResponse(SdkBaseModel):
    certificate: SigningCertificate = Field(alias="Certificate")


class UploadSigningCertificateResponseDict(TypedDict):
    certificate: SigningCertificateDict
