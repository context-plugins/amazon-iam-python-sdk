from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_status import JobStatusOrStr
from .enums.job_type import JobTypeOrStr
from .error_details import ErrorDetails, ErrorDetailsDict
from .service_last_accessed import ServiceLastAccessed, ServiceLastAccessedDict


class GetServiceLastAccessedDetailsResponse(SdkBaseModel):
    job_status: JobStatusOrStr = Field(alias="JobStatus")
    """The status of the job."""

    job_type: Optional[JobTypeOrStr] = Field(default=UNSET, alias="JobType")
    """The type of job. Service jobs return information about when each service was last accessed. Action jobs also
    include information about when tracked actions within the service were last accessed."""

    job_creation_date: RFC3339DateTime = Field(alias="JobCreationDate")
    """The date and time, in ISO 8601 date-time format, when the report job was created."""

    services_last_accessed: list[ServiceLastAccessed] = Field(alias="ServicesLastAccessed")
    """A ServiceLastAccessed object that contains details about the most recent attempt to access the service."""

    job_completion_date: RFC3339DateTime = Field(alias="JobCompletionDate")
    """The date and time, in ISO 8601 date-time format, when the generated report job was completed or failed. This
    field is null if the job is still in progress, as indicated by a job status value of IN_PROGRESS."""

    is_truncated: Optional[bool] = Field(default=UNSET, alias="IsTruncated")
    """A flag that indicates whether there are more items to return. If your results were truncated, you can make a
    subsequent pagination request using the Marker request parameter to retrieve more items. Note that IAM might return
    fewer than the MaxItems number of results even when there are more results available. We recommend that you check
    IsTruncated after every call to ensure that you receive all your results."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """When IsTruncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent pagination request."""

    error: Optional[ErrorDetails] = Field(default=UNSET, alias="Error")


class GetServiceLastAccessedDetailsResponseDict(TypedDict):
    job_status: JobStatusOrStr
    job_type: NotRequired[JobTypeOrStr]
    job_creation_date: RFC3339DateTime
    services_last_accessed: list[ServiceLastAccessedDict]
    job_completion_date: RFC3339DateTime
    is_truncated: NotRequired[bool]
    marker: NotRequired[str]
    error: NotRequired[ErrorDetailsDict]
