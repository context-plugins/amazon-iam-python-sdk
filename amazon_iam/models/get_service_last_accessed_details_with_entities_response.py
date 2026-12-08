from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .entity_details import EntityDetails, EntityDetailsDict
from .enums.job_status import JobStatusOrStr
from .error_details import ErrorDetails, ErrorDetailsDict


class GetServiceLastAccessedDetailsWithEntitiesResponse(SdkBaseModel):
    job_status: JobStatusOrStr = Field(alias="JobStatus")
    """The status of the job."""

    job_creation_date: RFC3339DateTime = Field(alias="JobCreationDate")
    """The date and time, in ISO 8601 date-time format, when the report job was created."""

    job_completion_date: RFC3339DateTime = Field(alias="JobCompletionDate")
    """The date and time, in ISO 8601 date-time format, when the generated report job was completed or failed. This
    field is null if the job is still in progress, as indicated by a job status value of IN_PROGRESS."""

    entity_details_list: list[EntityDetails] = Field(alias="EntityDetailsList")
    """An EntityDetailsList object that contains details about when an IAM entity (user or role) used group or policy
    permissions in an attempt to access the specified Amazon Web Services service."""

    is_truncated: Optional[bool] = Field(default=UNSET, alias="IsTruncated")
    """A flag that indicates whether there are more items to return. If your results were truncated, you can make a
    subsequent pagination request using the Marker request parameter to retrieve more items. Note that IAM might return
    fewer than the MaxItems number of results even when there are more results available. We recommend that you check
    IsTruncated after every call to ensure that you receive all your results."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """When IsTruncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent pagination request."""

    error: Optional[ErrorDetails] = Field(default=UNSET, alias="Error")


class GetServiceLastAccessedDetailsWithEntitiesResponseDict(TypedDict):
    job_status: JobStatusOrStr
    job_creation_date: RFC3339DateTime
    job_completion_date: RFC3339DateTime
    entity_details_list: list[EntityDetailsDict]
    is_truncated: NotRequired[bool]
    marker: NotRequired[str]
    error: NotRequired[ErrorDetailsDict]
