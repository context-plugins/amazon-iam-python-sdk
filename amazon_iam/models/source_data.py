from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SourceData(SdkBaseModel):
    """Exactly one member is set."""

    x509_certificate_data: Optional[str] = Field(default=UNSET, alias="x509CertificateData")
    """The PEM-encoded data for the certificate anchor. Included for trust anchors of type CERTIFICATE_BUNDLE."""

    acm_pca_arn: Optional[str] = Field(default=UNSET, alias="acmPcaArn")
    """The root certificate of the Private Certificate Authority specified by this ARN is used in trust validation for
    temporary credential requests. Included for trust anchors of type AWS_ACM_PCA."""


class SourceDataDict(TypedDict):
    x509_certificate_data: NotRequired[str]
    acm_pca_arn: NotRequired[str]
