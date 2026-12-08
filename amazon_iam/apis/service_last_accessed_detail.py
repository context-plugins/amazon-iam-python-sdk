from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.generate_service_last_accessed_details_error import (
    GenerateServiceLastAccessedDetailsErrorBody,
    generate_service_last_accessed_details_error_mapper,
)
from ..errors.get_service_last_accessed_details_error import (
    GetServiceLastAccessedDetailsErrorBody,
    get_service_last_accessed_details_error_mapper,
)
from ..errors.get_service_last_accessed_details_with_entities_error import (
    GetServiceLastAccessedDetailsWithEntitiesErrorBody,
    get_service_last_accessed_details_with_entities_error_mapper,
)
from ..models.action_generate_service_last_accessed_details_request import (
    ActionGenerateServiceLastAccessedDetailsRequest,
    ActionGenerateServiceLastAccessedDetailsRequestDict,
)
from ..models.action_get_service_last_accessed_details_request import (
    ActionGetServiceLastAccessedDetailsRequest,
    ActionGetServiceLastAccessedDetailsRequestDict,
)
from ..models.action_get_service_last_accessed_details_with_entities_request import (
    ActionGetServiceLastAccessedDetailsWithEntitiesRequest,
    ActionGetServiceLastAccessedDetailsWithEntitiesRequestDict,
)
from ..server.server import Server


class ServiceLastAccessedDetail:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ServiceLastAccessedDetailWithRawResponse(client, server, auth)

    def generate_service_last_accessed_details(
        self,
        body: ActionGenerateServiceLastAccessedDetailsRequest | ActionGenerateServiceLastAccessedDetailsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a report that includes details about when an IAM resource (user, group, role, or policy) was last
        used in an attempt to access Amazon Web Services services. Recent activity usually appears within four hours.
        IAM reports activity for at least the last 400 days, or less if your Region began supporting this feature within
        the last year. For more information, see Regions where data is tracked. For more information about services and
        actions for which action last accessed information is displayed, see IAM action last accessed information
        services and actions. The service last accessed data includes all attempts to access an Amazon Web Services API,
        not just the successful ones. This includes all attempts that were made using the Amazon Web Services Management
        Console, the Amazon Web Services API through any of the SDKs, or any of the command line tools. An unexpected
        entry in the service last accessed data does not mean that your account has been compromised, because the
        request might have been denied. Refer to your CloudTrail logs as the authoritative source for information about
        all API calls and whether they were successful or denied access. For more information, see Loggin

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.generate_service_last_accessed_details(body, request_options=request_options)
        )

    def get_service_last_accessed_details(
        self,
        body: ActionGetServiceLastAccessedDetailsRequest | ActionGetServiceLastAccessedDetailsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a service last accessed report that was created using the GenerateServiceLastAccessedDetails
        operation. You can use the JobId parameter in GetServiceLastAccessedDetails to retrieve the status of your
        report job. When the report is complete, you can retrieve the generated report. The report includes a list of
        Amazon Web Services services that the resource (user, group, role, or managed policy) can access. Service last
        accessed data does not use other policy types when determining whether a resource could access a service. These
        other policy types include resource-based policies, access control lists, Organizations policies, IAM
        permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more about
        the evaluation of policy types, see Evaluating policies in the IAM User Guide. For each service that the
        resource could access using permissions policies, the operation returns details about the most recent access
        attempt. If there was no attempt, the service is listed without details about the most recent attempt to access
        the service. If the operation fails, the GetServiceLastAccessedDetails operation returns the reason that it
        failed. Th

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_service_last_accessed_details(body, request_options=request_options))

    def get_service_last_accessed_details_with_entities(
        self,
        body: (
            ActionGetServiceLastAccessedDetailsWithEntitiesRequest
            | ActionGetServiceLastAccessedDetailsWithEntitiesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """After you generate a group or policy report using the GenerateServiceLastAccessedDetails operation, you can
        use the JobId parameter in GetServiceLastAccessedDetailsWithEntities. This operation retrieves the status of
        your report job and a list of entities that could have used group or policy permissions to access the specified
        service. Group – For a group report, this operation returns a list of users in the group that could have used
        the group’s policies in an attempt to access the service. Policy – For a policy report, this operation returns a
        list of entities (users or roles) that could have used the policy in an attempt to access the service. You can
        also use this operation for user or role reports to retrieve details about those entities. If the operation
        fails, the GetServiceLastAccessedDetailsWithEntities operation returns the reason that it failed. By default,
        the list of associated entities is sorted by date, with the most recent access listed first.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_service_last_accessed_details_with_entities(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ServiceLastAccessedDetailWithRawResponse:
        return self._with_raw_response


class AsyncServiceLastAccessedDetail:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncServiceLastAccessedDetailWithRawResponse(client, server, auth)

    async def generate_service_last_accessed_details(
        self,
        body: ActionGenerateServiceLastAccessedDetailsRequest | ActionGenerateServiceLastAccessedDetailsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a report that includes details about when an IAM resource (user, group, role, or policy) was last
        used in an attempt to access Amazon Web Services services. Recent activity usually appears within four hours.
        IAM reports activity for at least the last 400 days, or less if your Region began supporting this feature within
        the last year. For more information, see Regions where data is tracked. For more information about services and
        actions for which action last accessed information is displayed, see IAM action last accessed information
        services and actions. The service last accessed data includes all attempts to access an Amazon Web Services API,
        not just the successful ones. This includes all attempts that were made using the Amazon Web Services Management
        Console, the Amazon Web Services API through any of the SDKs, or any of the command line tools. An unexpected
        entry in the service last accessed data does not mean that your account has been compromised, because the
        request might have been denied. Refer to your CloudTrail logs as the authoritative source for information about
        all API calls and whether they were successful or denied access. For more information, see Loggin

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.generate_service_last_accessed_details(body, request_options=request_options)
        )

    async def get_service_last_accessed_details(
        self,
        body: ActionGetServiceLastAccessedDetailsRequest | ActionGetServiceLastAccessedDetailsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a service last accessed report that was created using the GenerateServiceLastAccessedDetails
        operation. You can use the JobId parameter in GetServiceLastAccessedDetails to retrieve the status of your
        report job. When the report is complete, you can retrieve the generated report. The report includes a list of
        Amazon Web Services services that the resource (user, group, role, or managed policy) can access. Service last
        accessed data does not use other policy types when determining whether a resource could access a service. These
        other policy types include resource-based policies, access control lists, Organizations policies, IAM
        permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more about
        the evaluation of policy types, see Evaluating policies in the IAM User Guide. For each service that the
        resource could access using permissions policies, the operation returns details about the most recent access
        attempt. If there was no attempt, the service is listed without details about the most recent attempt to access
        the service. If the operation fails, the GetServiceLastAccessedDetails operation returns the reason that it
        failed. Th

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_service_last_accessed_details(body, request_options=request_options)
        )

    async def get_service_last_accessed_details_with_entities(
        self,
        body: (
            ActionGetServiceLastAccessedDetailsWithEntitiesRequest
            | ActionGetServiceLastAccessedDetailsWithEntitiesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """After you generate a group or policy report using the GenerateServiceLastAccessedDetails operation, you can
        use the JobId parameter in GetServiceLastAccessedDetailsWithEntities. This operation retrieves the status of
        your report job and a list of entities that could have used group or policy permissions to access the specified
        service. Group – For a group report, this operation returns a list of users in the group that could have used
        the group’s policies in an attempt to access the service. Policy – For a policy report, this operation returns a
        list of entities (users or roles) that could have used the policy in an attempt to access the service. You can
        also use this operation for user or role reports to retrieve details about those entities. If the operation
        fails, the GetServiceLastAccessedDetailsWithEntities operation returns the reason that it failed. By default,
        the list of associated entities is sorted by date, with the most recent access listed first.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_service_last_accessed_details_with_entities(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncServiceLastAccessedDetailWithRawResponse:
        return self._with_raw_response


class ServiceLastAccessedDetailWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def generate_service_last_accessed_details(
        self,
        body: ActionGenerateServiceLastAccessedDetailsRequest | ActionGenerateServiceLastAccessedDetailsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GenerateServiceLastAccessedDetailsErrorBody]:
        """Generates a report that includes details about when an IAM resource (user, group, role, or policy) was last
        used in an attempt to access Amazon Web Services services. Recent activity usually appears within four hours.
        IAM reports activity for at least the last 400 days, or less if your Region began supporting this feature within
        the last year. For more information, see Regions where data is tracked. For more information about services and
        actions for which action last accessed information is displayed, see IAM action last accessed information
        services and actions. The service last accessed data includes all attempts to access an Amazon Web Services API,
        not just the successful ones. This includes all attempts that were made using the Amazon Web Services Management
        Console, the Amazon Web Services API through any of the SDKs, or any of the command line tools. An unexpected
        entry in the service last accessed data does not mean that your account has been compromised, because the
        request might have been denied. Refer to your CloudTrail logs as the authoritative source for information about
        all API calls and whether they were successful or denied access. For more information, see Loggin

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GenerateServiceLastAccessedDetails"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGenerateServiceLastAccessedDetailsRequest
                        | ActionGenerateServiceLastAccessedDetailsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=generate_service_last_accessed_details_error_mapper,
            request_options=request_options,
        )

    def get_service_last_accessed_details(
        self,
        body: ActionGetServiceLastAccessedDetailsRequest | ActionGetServiceLastAccessedDetailsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetServiceLastAccessedDetailsErrorBody]:
        """Retrieves a service last accessed report that was created using the GenerateServiceLastAccessedDetails
        operation. You can use the JobId parameter in GetServiceLastAccessedDetails to retrieve the status of your
        report job. When the report is complete, you can retrieve the generated report. The report includes a list of
        Amazon Web Services services that the resource (user, group, role, or managed policy) can access. Service last
        accessed data does not use other policy types when determining whether a resource could access a service. These
        other policy types include resource-based policies, access control lists, Organizations policies, IAM
        permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more about
        the evaluation of policy types, see Evaluating policies in the IAM User Guide. For each service that the
        resource could access using permissions policies, the operation returns details about the most recent access
        attempt. If there was no attempt, the service is listed without details about the most recent attempt to access
        the service. If the operation fails, the GetServiceLastAccessedDetails operation returns the reason that it
        failed. Th

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetServiceLastAccessedDetails"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetServiceLastAccessedDetailsRequest | ActionGetServiceLastAccessedDetailsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_service_last_accessed_details_error_mapper,
            request_options=request_options,
        )

    def get_service_last_accessed_details_with_entities(
        self,
        body: (
            ActionGetServiceLastAccessedDetailsWithEntitiesRequest
            | ActionGetServiceLastAccessedDetailsWithEntitiesRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetServiceLastAccessedDetailsWithEntitiesErrorBody]:
        """After you generate a group or policy report using the GenerateServiceLastAccessedDetails operation, you can
        use the JobId parameter in GetServiceLastAccessedDetailsWithEntities. This operation retrieves the status of
        your report job and a list of entities that could have used group or policy permissions to access the specified
        service. Group – For a group report, this operation returns a list of users in the group that could have used
        the group’s policies in an attempt to access the service. Policy – For a policy report, this operation returns a
        list of entities (users or roles) that could have used the policy in an attempt to access the service. You can
        also use this operation for user or role reports to retrieve details about those entities. If the operation
        fails, the GetServiceLastAccessedDetailsWithEntities operation returns the reason that it failed. By default,
        the list of associated entities is sorted by date, with the most recent access listed first.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetServiceLastAccessedDetailsWithEntities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetServiceLastAccessedDetailsWithEntitiesRequest
                        | ActionGetServiceLastAccessedDetailsWithEntitiesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_service_last_accessed_details_with_entities_error_mapper,
            request_options=request_options,
        )


class AsyncServiceLastAccessedDetailWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def generate_service_last_accessed_details(
        self,
        body: ActionGenerateServiceLastAccessedDetailsRequest | ActionGenerateServiceLastAccessedDetailsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GenerateServiceLastAccessedDetailsErrorBody]:
        """Generates a report that includes details about when an IAM resource (user, group, role, or policy) was last
        used in an attempt to access Amazon Web Services services. Recent activity usually appears within four hours.
        IAM reports activity for at least the last 400 days, or less if your Region began supporting this feature within
        the last year. For more information, see Regions where data is tracked. For more information about services and
        actions for which action last accessed information is displayed, see IAM action last accessed information
        services and actions. The service last accessed data includes all attempts to access an Amazon Web Services API,
        not just the successful ones. This includes all attempts that were made using the Amazon Web Services Management
        Console, the Amazon Web Services API through any of the SDKs, or any of the command line tools. An unexpected
        entry in the service last accessed data does not mean that your account has been compromised, because the
        request might have been denied. Refer to your CloudTrail logs as the authoritative source for information about
        all API calls and whether they were successful or denied access. For more information, see Loggin

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GenerateServiceLastAccessedDetails"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGenerateServiceLastAccessedDetailsRequest
                        | ActionGenerateServiceLastAccessedDetailsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=generate_service_last_accessed_details_error_mapper,
            request_options=request_options,
        )

    async def get_service_last_accessed_details(
        self,
        body: ActionGetServiceLastAccessedDetailsRequest | ActionGetServiceLastAccessedDetailsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetServiceLastAccessedDetailsErrorBody]:
        """Retrieves a service last accessed report that was created using the GenerateServiceLastAccessedDetails
        operation. You can use the JobId parameter in GetServiceLastAccessedDetails to retrieve the status of your
        report job. When the report is complete, you can retrieve the generated report. The report includes a list of
        Amazon Web Services services that the resource (user, group, role, or managed policy) can access. Service last
        accessed data does not use other policy types when determining whether a resource could access a service. These
        other policy types include resource-based policies, access control lists, Organizations policies, IAM
        permissions boundaries, and STS assume role policies. It only applies permissions policy logic. For more about
        the evaluation of policy types, see Evaluating policies in the IAM User Guide. For each service that the
        resource could access using permissions policies, the operation returns details about the most recent access
        attempt. If there was no attempt, the service is listed without details about the most recent attempt to access
        the service. If the operation fails, the GetServiceLastAccessedDetails operation returns the reason that it
        failed. Th

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetServiceLastAccessedDetails"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetServiceLastAccessedDetailsRequest | ActionGetServiceLastAccessedDetailsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_service_last_accessed_details_error_mapper,
            request_options=request_options,
        )

    async def get_service_last_accessed_details_with_entities(
        self,
        body: (
            ActionGetServiceLastAccessedDetailsWithEntitiesRequest
            | ActionGetServiceLastAccessedDetailsWithEntitiesRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetServiceLastAccessedDetailsWithEntitiesErrorBody]:
        """After you generate a group or policy report using the GenerateServiceLastAccessedDetails operation, you can
        use the JobId parameter in GetServiceLastAccessedDetailsWithEntities. This operation retrieves the status of
        your report job and a list of entities that could have used group or policy permissions to access the specified
        service. Group – For a group report, this operation returns a list of users in the group that could have used
        the group’s policies in an attempt to access the service. Policy – For a policy report, this operation returns a
        list of entities (users or roles) that could have used the policy in an attempt to access the service. You can
        also use this operation for user or role reports to retrieve details about those entities. If the operation
        fails, the GetServiceLastAccessedDetailsWithEntities operation returns the reason that it failed. By default,
        the list of associated entities is sorted by date, with the most recent access listed first.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetServiceLastAccessedDetailsWithEntities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionGetServiceLastAccessedDetailsWithEntitiesRequest
                        | ActionGetServiceLastAccessedDetailsWithEntitiesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_service_last_accessed_details_with_entities_error_mapper,
            request_options=request_options,
        )
