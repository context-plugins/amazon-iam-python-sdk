from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .access_detail import AccessDetail, AccessDetailDict
from .enums.job_status import JobStatusOrStr
from .error_details import ErrorDetails, ErrorDetailsDict


class GetOrganizationsAccessReportResponse(SdkBaseModel):
    job_status: JobStatusOrStr = Field(alias="JobStatus")
    """The status of the job."""

    job_creation_date: RFC3339DateTime = Field(alias="JobCreationDate")
    """The date and time, in ISO 8601 date-time format, when the report job was created."""

    job_completion_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="JobCompletionDate")
    """The date and time, in ISO 8601 date-time format, when the generated report job was completed or failed. This
    field is null if the job is still in progress, as indicated by a job status value of IN_PROGRESS."""

    number_of_services_accessible: Optional[int] = Field(default=UNSET, alias="NumberOfServicesAccessible")
    """The number of services that the applicable SCPs allow account principals to access."""

    number_of_services_not_accessed: Optional[int] = Field(default=UNSET, alias="NumberOfServicesNotAccessed")
    """The number of services that account principals are allowed but did not attempt to access."""

    access_details: Optional[list[AccessDetail]] = Field(default=UNSET, alias="AccessDetails")
    """An object that contains details about the most recent attempt to access the service."""

    is_truncated: Optional[bool] = Field(default=UNSET, alias="IsTruncated")
    """A flag that indicates whether there are more items to return. If your results were truncated, you can make a
    subsequent pagination request using the Marker request parameter to retrieve more items. Note that IAM might return
    fewer than the MaxItems number of results even when there are more results available. We recommend that you check
    IsTruncated after every call to ensure that you receive all your results."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """When IsTruncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent pagination request."""

    error_details: Optional[ErrorDetails] = Field(default=UNSET, alias="ErrorDetails")


class GetOrganizationsAccessReportResponseDict(TypedDict):
    job_status: JobStatusOrStr
    job_creation_date: RFC3339DateTime
    job_completion_date: NotRequired[RFC3339DateTime]
    number_of_services_accessible: NotRequired[int]
    number_of_services_not_accessed: NotRequired[int]
    access_details: NotRequired[list[AccessDetailDict]]
    is_truncated: NotRequired[bool]
    marker: NotRequired[str]
    error_details: NotRequired[ErrorDetailsDict]
