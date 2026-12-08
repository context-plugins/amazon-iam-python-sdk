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
from ..errors.create_policy_version_error import CreatePolicyVersionErrorBody, create_policy_version_error_mapper
from ..errors.delete_policy_version_error import DeletePolicyVersionErrorBody, delete_policy_version_error_mapper
from ..errors.get_policy_version_error import GetPolicyVersionErrorBody, get_policy_version_error_mapper
from ..errors.list_policy_versions_error import ListPolicyVersionsErrorBody, list_policy_versions_error_mapper
from ..models.action_create_policy_version_request import (
    ActionCreatePolicyVersionRequest,
    ActionCreatePolicyVersionRequestDict,
)
from ..models.action_delete_policy_version_request import (
    ActionDeletePolicyVersionRequest,
    ActionDeletePolicyVersionRequestDict,
)
from ..models.action_get_policy_version_request import ActionGetPolicyVersionRequest, ActionGetPolicyVersionRequestDict
from ..models.action_list_policy_versions_request import (
    ActionListPolicyVersionsRequest,
    ActionListPolicyVersionsRequestDict,
)
from ..server.server import Server


class PolicyVersionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PolicyVersionApiWithRawResponse(client, server, auth)

    def create_policy_version(
        self,
        body: ActionCreatePolicyVersionRequest | ActionCreatePolicyVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new version of the specified managed policy. To update a managed policy, you create a new policy
        version. A managed policy can have up to five versions. If the policy has five versions, you must delete an
        existing version using DeletePolicyVersion before you create a new version. Optionally, you can set the new
        version as the policy's default version. The default version is the version that is in effect for the IAM users,
        groups, and roles to which the policy is attached. For more information about managed policy versions, see
        Versioning for managed policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; MalformedPolicyDocumentException LimitExceededException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_policy_version(body, request_options=request_options))

    def delete_policy_version(
        self,
        body: ActionDeletePolicyVersionRequest | ActionDeletePolicyVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified version from the specified managed policy. You cannot delete the default version from a
        policy using this operation. To delete the default version from a policy, use DeletePolicy. To find out which
        version of a policy is marked as the default version, use ListPolicyVersions. For information about versions for
        managed policies, see Versioning for managed policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException; LimitExceededException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_policy_version(body, request_options=request_options))

    def get_policy_version(
        self,
        body: ActionGetPolicyVersionRequest | ActionGetPolicyVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the specified version of the specified managed policy, including the policy
        document. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL
        decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the
        decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar
        functionality, and some SDKs do this decoding automatically. To list the available versions for a policy, use
        ListPolicyVersions. This operation retrieves information about managed policies. To retrieve information about
        an inline policy that is embedded in a user, group, or role, use GetUserPolicy, GetGroupPolicy, or
        GetRolePolicy. For more information about the types of policies, see Managed policies and inline policies in the
        IAM User Guide. For more information about managed policy versions, see Versioning for managed policies in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_policy_version(body, request_options=request_options))

    def list_policy_versions(
        self,
        body: ActionListPolicyVersionsRequest | ActionListPolicyVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists information about the versions of the specified managed policy, including the version that is currently
        set as the policy's default version. For more information about managed policies, see Managed policies and
        inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_policy_versions(body, request_options=request_options))

    @property
    def with_raw_response(self) -> PolicyVersionApiWithRawResponse:
        return self._with_raw_response


class AsyncPolicyVersionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPolicyVersionApiWithRawResponse(client, server, auth)

    async def create_policy_version(
        self,
        body: ActionCreatePolicyVersionRequest | ActionCreatePolicyVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new version of the specified managed policy. To update a managed policy, you create a new policy
        version. A managed policy can have up to five versions. If the policy has five versions, you must delete an
        existing version using DeletePolicyVersion before you create a new version. Optionally, you can set the new
        version as the policy's default version. The default version is the version that is in effect for the IAM users,
        groups, and roles to which the policy is attached. For more information about managed policy versions, see
        Versioning for managed policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; MalformedPolicyDocumentException LimitExceededException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_policy_version(body, request_options=request_options))

    async def delete_policy_version(
        self,
        body: ActionDeletePolicyVersionRequest | ActionDeletePolicyVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified version from the specified managed policy. You cannot delete the default version from a
        policy using this operation. To delete the default version from a policy, use DeletePolicy. To find out which
        version of a policy is marked as the default version, use ListPolicyVersions. For information about versions for
        managed policies, see Versioning for managed policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException; LimitExceededException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_policy_version(body, request_options=request_options))

    async def get_policy_version(
        self,
        body: ActionGetPolicyVersionRequest | ActionGetPolicyVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about the specified version of the specified managed policy, including the policy
        document. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL
        decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the
        decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar
        functionality, and some SDKs do this decoding automatically. To list the available versions for a policy, use
        ListPolicyVersions. This operation retrieves information about managed policies. To retrieve information about
        an inline policy that is embedded in a user, group, or role, use GetUserPolicy, GetGroupPolicy, or
        GetRolePolicy. For more information about the types of policies, see Managed policies and inline policies in the
        IAM User Guide. For more information about managed policy versions, see Versioning for managed policies in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_policy_version(body, request_options=request_options))

    async def list_policy_versions(
        self,
        body: ActionListPolicyVersionsRequest | ActionListPolicyVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists information about the versions of the specified managed policy, including the version that is currently
        set as the policy's default version. For more information about managed policies, see Managed policies and
        inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_policy_versions(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPolicyVersionApiWithRawResponse:
        return self._with_raw_response


class PolicyVersionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_policy_version(
        self,
        body: ActionCreatePolicyVersionRequest | ActionCreatePolicyVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePolicyVersionErrorBody]:
        """Creates a new version of the specified managed policy. To update a managed policy, you create a new policy
        version. A managed policy can have up to five versions. If the policy has five versions, you must delete an
        existing version using DeletePolicyVersion before you create a new version. Optionally, you can set the new
        version as the policy's default version. The default version is the version that is in effect for the IAM users,
        groups, and roles to which the policy is attached. For more information about managed policy versions, see
        Versioning for managed policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreatePolicyVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreatePolicyVersionRequest | ActionCreatePolicyVersionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_policy_version_error_mapper,
            request_options=request_options,
        )

    def delete_policy_version(
        self,
        body: ActionDeletePolicyVersionRequest | ActionDeletePolicyVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePolicyVersionErrorBody]:
        """Deletes the specified version from the specified managed policy. You cannot delete the default version from a
        policy using this operation. To delete the default version from a policy, use DeletePolicy. To find out which
        version of a policy is marked as the default version, use ListPolicyVersions. For information about versions for
        managed policies, see Versioning for managed policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeletePolicyVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeletePolicyVersionRequest | ActionDeletePolicyVersionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_policy_version_error_mapper,
            request_options=request_options,
        )

    def get_policy_version(
        self,
        body: ActionGetPolicyVersionRequest | ActionGetPolicyVersionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPolicyVersionErrorBody]:
        """Retrieves information about the specified version of the specified managed policy, including the policy
        document. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL
        decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the
        decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar
        functionality, and some SDKs do this decoding automatically. To list the available versions for a policy, use
        ListPolicyVersions. This operation retrieves information about managed policies. To retrieve information about
        an inline policy that is embedded in a user, group, or role, use GetUserPolicy, GetGroupPolicy, or
        GetRolePolicy. For more information about the types of policies, see Managed policies and inline policies in the
        IAM User Guide. For more information about managed policy versions, see Versioning for managed policies in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetPolicyVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetPolicyVersionRequest | ActionGetPolicyVersionRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_policy_version_error_mapper,
            request_options=request_options,
        )

    def list_policy_versions(
        self,
        body: ActionListPolicyVersionsRequest | ActionListPolicyVersionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPolicyVersionsErrorBody]:
        """Lists information about the versions of the specified managed policy, including the version that is currently
        set as the policy's default version. For more information about managed policies, see Managed policies and
        inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListPolicyVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListPolicyVersionsRequest | ActionListPolicyVersionsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_policy_versions_error_mapper,
            request_options=request_options,
        )


class AsyncPolicyVersionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_policy_version(
        self,
        body: ActionCreatePolicyVersionRequest | ActionCreatePolicyVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePolicyVersionErrorBody]:
        """Creates a new version of the specified managed policy. To update a managed policy, you create a new policy
        version. A managed policy can have up to five versions. If the policy has five versions, you must delete an
        existing version using DeletePolicyVersion before you create a new version. Optionally, you can set the new
        version as the policy's default version. The default version is the version that is in effect for the IAM users,
        groups, and roles to which the policy is attached. For more information about managed policy versions, see
        Versioning for managed policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreatePolicyVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreatePolicyVersionRequest | ActionCreatePolicyVersionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_policy_version_error_mapper,
            request_options=request_options,
        )

    async def delete_policy_version(
        self,
        body: ActionDeletePolicyVersionRequest | ActionDeletePolicyVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePolicyVersionErrorBody]:
        """Deletes the specified version from the specified managed policy. You cannot delete the default version from a
        policy using this operation. To delete the default version from a policy, use DeletePolicy. To find out which
        version of a policy is marked as the default version, use ListPolicyVersions. For information about versions for
        managed policies, see Versioning for managed policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeletePolicyVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeletePolicyVersionRequest | ActionDeletePolicyVersionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_policy_version_error_mapper,
            request_options=request_options,
        )

    async def get_policy_version(
        self,
        body: ActionGetPolicyVersionRequest | ActionGetPolicyVersionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPolicyVersionErrorBody]:
        """Retrieves information about the specified version of the specified managed policy, including the policy
        document. Policies returned by this operation are URL-encoded compliant with RFC 3986. You can use a URL
        decoding method to convert the policy back to plain JSON text. For example, if you use Java, you can use the
        decode method of the java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar
        functionality, and some SDKs do this decoding automatically. To list the available versions for a policy, use
        ListPolicyVersions. This operation retrieves information about managed policies. To retrieve information about
        an inline policy that is embedded in a user, group, or role, use GetUserPolicy, GetGroupPolicy, or
        GetRolePolicy. For more information about the types of policies, see Managed policies and inline policies in the
        IAM User Guide. For more information about managed policy versions, see Versioning for managed policies in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetPolicyVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetPolicyVersionRequest | ActionGetPolicyVersionRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_policy_version_error_mapper,
            request_options=request_options,
        )

    async def list_policy_versions(
        self,
        body: ActionListPolicyVersionsRequest | ActionListPolicyVersionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPolicyVersionsErrorBody]:
        """Lists information about the versions of the specified managed policy, including the version that is currently
        set as the policy's default version. For more information about managed policies, see Managed policies and
        inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListPolicyVersions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListPolicyVersionsRequest | ActionListPolicyVersionsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_policy_versions_error_mapper,
            request_options=request_options,
        )
