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
from ..errors.attach_user_policy2_error import AttachUserPolicy2ErrorBody, attach_user_policy2_error_mapper
from ..errors.delete_user_policy_error import DeleteUserPolicyErrorBody, delete_user_policy_error_mapper
from ..errors.detach_user_policy2_error import DetachUserPolicy2ErrorBody, detach_user_policy2_error_mapper
from ..errors.get_user_policy_error import GetUserPolicyErrorBody, get_user_policy_error_mapper
from ..errors.list_user_policies_error import ListUserPoliciesErrorBody, list_user_policies_error_mapper
from ..errors.put_user_policy_error import PutUserPolicyErrorBody, put_user_policy_error_mapper
from ..models.action_attach_user_policy_request import ActionAttachUserPolicyRequest, ActionAttachUserPolicyRequestDict
from ..models.action_delete_user_policy_request import ActionDeleteUserPolicyRequest, ActionDeleteUserPolicyRequestDict
from ..models.action_detach_user_policy_request import ActionDetachUserPolicyRequest, ActionDetachUserPolicyRequestDict
from ..models.action_get_user_policy_request import ActionGetUserPolicyRequest, ActionGetUserPolicyRequestDict
from ..models.action_list_user_policies_request import ActionListUserPoliciesRequest, ActionListUserPoliciesRequestDict
from ..models.action_put_user_policy_request import ActionPutUserPolicyRequest, ActionPutUserPolicyRequestDict
from ..server.server import Server


class UserPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UserPolicyWithRawResponse(client, server, auth)

    def attach_user_policy2(
        self,
        body: ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified managed policy to the specified user. You use this operation to attach a managed
        policy to a user. To embed an inline policy in a user, use PutUserPolicy . As a best practice, you can validate
        your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about
        policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; PolicyNotAttachableException LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.attach_user_policy2(body, request_options=request_options))

    def delete_user_policy(
        self,
        body: ActionDeleteUserPolicyRequest | ActionDeleteUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified inline policy that is embedded in the specified IAM user. A user can also have managed
        policies attached to it. To detach a managed policy from a user, use DetachUserPolicy. For more information
        about policies, refer to Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_user_policy(body, request_options=request_options))

    def detach_user_policy2(
        self,
        body: ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified managed policy from the specified user. A user can also have inline policies embedded
        with it. To delete an inline policy, use DeleteUserPolicy. For information about policies, see Managed policies
        and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_user_policy2(body, request_options=request_options))

    def get_user_policy(
        self,
        body: ActionGetUserPolicyRequest | ActionGetUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the specified inline policy document that is embedded in the specified IAM user. Policies returned
        by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the
        policy back to plain JSON text. For example, if you use Java, you can use the decode method of the
        java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and
        some SDKs do this decoding automatically. An IAM user can also have managed policies attached to it. To retrieve
        a managed policy document that is attached to a user, use GetPolicy to determine the policy's default version.
        Then use GetPolicyVersion to retrieve the policy document. For more information about policies, see Managed
        policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_user_policy(body, request_options=request_options))

    def list_user_policies(
        self,
        body: ActionListUserPoliciesRequest | ActionListUserPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the names of the inline policies embedded in the specified IAM user. An IAM user can also have managed
        policies attached to it. To list the managed policies that are attached to a user, use ListAttachedUserPolicies.
        For more information about policies, see Managed policies and inline policies in the IAM User Guide. You can
        paginate the results using the MaxItems and Marker parameters. If there are no inline policies embedded with the
        specified user, the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_user_policies(body, request_options=request_options))

    def put_user_policy(
        self,
        body: ActionPutUserPolicyRequest | ActionPutUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates an inline policy document that is embedded in the specified IAM user. An IAM user can also
        have a managed policy attached to it. To attach a managed policy to a user, use AttachUserPolicy . To create a
        new managed policy, use CreatePolicy . For information about policies, see Managed policies and inline policies
        in the IAM User Guide. For information about the maximum number of inline policies that you can embed in a user,
        see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use POST rather
        than GET when calling PutUserPolicy. For general information about using the Query API with IAM, see Making
        query requests in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException MalformedPolicyDocumentException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_user_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> UserPolicyWithRawResponse:
        return self._with_raw_response


class AsyncUserPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUserPolicyWithRawResponse(client, server, auth)

    async def attach_user_policy2(
        self,
        body: ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified managed policy to the specified user. You use this operation to attach a managed
        policy to a user. To embed an inline policy in a user, use PutUserPolicy . As a best practice, you can validate
        your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about
        policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; PolicyNotAttachableException LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.attach_user_policy2(body, request_options=request_options))

    async def delete_user_policy(
        self,
        body: ActionDeleteUserPolicyRequest | ActionDeleteUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified inline policy that is embedded in the specified IAM user. A user can also have managed
        policies attached to it. To detach a managed policy from a user, use DetachUserPolicy. For more information
        about policies, refer to Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_user_policy(body, request_options=request_options))

    async def detach_user_policy2(
        self,
        body: ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified managed policy from the specified user. A user can also have inline policies embedded
        with it. To delete an inline policy, use DeleteUserPolicy. For information about policies, see Managed policies
        and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detach_user_policy2(body, request_options=request_options))

    async def get_user_policy(
        self,
        body: ActionGetUserPolicyRequest | ActionGetUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the specified inline policy document that is embedded in the specified IAM user. Policies returned
        by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the
        policy back to plain JSON text. For example, if you use Java, you can use the decode method of the
        java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and
        some SDKs do this decoding automatically. An IAM user can also have managed policies attached to it. To retrieve
        a managed policy document that is attached to a user, use GetPolicy to determine the policy's default version.
        Then use GetPolicyVersion to retrieve the policy document. For more information about policies, see Managed
        policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_user_policy(body, request_options=request_options))

    async def list_user_policies(
        self,
        body: ActionListUserPoliciesRequest | ActionListUserPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the names of the inline policies embedded in the specified IAM user. An IAM user can also have managed
        policies attached to it. To list the managed policies that are attached to a user, use ListAttachedUserPolicies.
        For more information about policies, see Managed policies and inline policies in the IAM User Guide. You can
        paginate the results using the MaxItems and Marker parameters. If there are no inline policies embedded with the
        specified user, the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_user_policies(body, request_options=request_options))

    async def put_user_policy(
        self,
        body: ActionPutUserPolicyRequest | ActionPutUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates an inline policy document that is embedded in the specified IAM user. An IAM user can also
        have a managed policy attached to it. To attach a managed policy to a user, use AttachUserPolicy . To create a
        new managed policy, use CreatePolicy . For information about policies, see Managed policies and inline policies
        in the IAM User Guide. For information about the maximum number of inline policies that you can embed in a user,
        see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use POST rather
        than GET when calling PutUserPolicy. For general information about using the Query API with IAM, see Making
        query requests in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException MalformedPolicyDocumentException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_user_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUserPolicyWithRawResponse:
        return self._with_raw_response


class UserPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_user_policy2(
        self,
        body: ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachUserPolicy2ErrorBody]:
        """Attaches the specified managed policy to the specified user. You use this operation to attach a managed
        policy to a user. To embed an inline policy in a user, use PutUserPolicy . As a best practice, you can validate
        your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about
        policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_user_policy2_error_mapper,
            request_options=request_options,
        )

    def delete_user_policy(
        self,
        body: ActionDeleteUserPolicyRequest | ActionDeleteUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserPolicyErrorBody]:
        """Deletes the specified inline policy that is embedded in the specified IAM user. A user can also have managed
        policies attached to it. To detach a managed policy from a user, use DetachUserPolicy. For more information
        about policies, refer to Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteUserPolicyRequest | ActionDeleteUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_policy_error_mapper,
            request_options=request_options,
        )

    def detach_user_policy2(
        self,
        body: ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachUserPolicy2ErrorBody]:
        """Removes the specified managed policy from the specified user. A user can also have inline policies embedded
        with it. To delete an inline policy, use DeleteUserPolicy. For information about policies, see Managed policies
        and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_user_policy2_error_mapper,
            request_options=request_options,
        )

    def get_user_policy(
        self,
        body: ActionGetUserPolicyRequest | ActionGetUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUserPolicyErrorBody]:
        """Retrieves the specified inline policy document that is embedded in the specified IAM user. Policies returned
        by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the
        policy back to plain JSON text. For example, if you use Java, you can use the decode method of the
        java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and
        some SDKs do this decoding automatically. An IAM user can also have managed policies attached to it. To retrieve
        a managed policy document that is attached to a user, use GetPolicy to determine the policy's default version.
        Then use GetPolicyVersion to retrieve the policy document. For more information about policies, see Managed
        policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetUserPolicyRequest | ActionGetUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_user_policy_error_mapper,
            request_options=request_options,
        )

    def list_user_policies(
        self,
        body: ActionListUserPoliciesRequest | ActionListUserPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUserPoliciesErrorBody]:
        """Lists the names of the inline policies embedded in the specified IAM user. An IAM user can also have managed
        policies attached to it. To list the managed policies that are attached to a user, use ListAttachedUserPolicies.
        For more information about policies, see Managed policies and inline policies in the IAM User Guide. You can
        paginate the results using the MaxItems and Marker parameters. If there are no inline policies embedded with the
        specified user, the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListUserPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListUserPoliciesRequest | ActionListUserPoliciesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_user_policies_error_mapper,
            request_options=request_options,
        )

    def put_user_policy(
        self,
        body: ActionPutUserPolicyRequest | ActionPutUserPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutUserPolicyErrorBody]:
        """Adds or updates an inline policy document that is embedded in the specified IAM user. An IAM user can also
        have a managed policy attached to it. To attach a managed policy to a user, use AttachUserPolicy . To create a
        new managed policy, use CreatePolicy . For information about policies, see Managed policies and inline policies
        in the IAM User Guide. For information about the maximum number of inline policies that you can embed in a user,
        see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use POST rather
        than GET when calling PutUserPolicy. For general information about using the Query API with IAM, see Making
        query requests in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutUserPolicyRequest | ActionPutUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_user_policy_error_mapper,
            request_options=request_options,
        )


class AsyncUserPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_user_policy2(
        self,
        body: ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachUserPolicy2ErrorBody]:
        """Attaches the specified managed policy to the specified user. You use this operation to attach a managed
        policy to a user. To embed an inline policy in a user, use PutUserPolicy . As a best practice, you can validate
        your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more information about
        policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachUserPolicyRequest | ActionAttachUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_user_policy2_error_mapper,
            request_options=request_options,
        )

    async def delete_user_policy(
        self,
        body: ActionDeleteUserPolicyRequest | ActionDeleteUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserPolicyErrorBody]:
        """Deletes the specified inline policy that is embedded in the specified IAM user. A user can also have managed
        policies attached to it. To detach a managed policy from a user, use DetachUserPolicy. For more information
        about policies, refer to Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteUserPolicyRequest | ActionDeleteUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_policy_error_mapper,
            request_options=request_options,
        )

    async def detach_user_policy2(
        self,
        body: ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachUserPolicy2ErrorBody]:
        """Removes the specified managed policy from the specified user. A user can also have inline policies embedded
        with it. To delete an inline policy, use DeleteUserPolicy. For information about policies, see Managed policies
        and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachUserPolicyRequest | ActionDetachUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_user_policy2_error_mapper,
            request_options=request_options,
        )

    async def get_user_policy(
        self,
        body: ActionGetUserPolicyRequest | ActionGetUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUserPolicyErrorBody]:
        """Retrieves the specified inline policy document that is embedded in the specified IAM user. Policies returned
        by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the
        policy back to plain JSON text. For example, if you use Java, you can use the decode method of the
        java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and
        some SDKs do this decoding automatically. An IAM user can also have managed policies attached to it. To retrieve
        a managed policy document that is attached to a user, use GetPolicy to determine the policy's default version.
        Then use GetPolicyVersion to retrieve the policy document. For more information about policies, see Managed
        policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetUserPolicyRequest | ActionGetUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_user_policy_error_mapper,
            request_options=request_options,
        )

    async def list_user_policies(
        self,
        body: ActionListUserPoliciesRequest | ActionListUserPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUserPoliciesErrorBody]:
        """Lists the names of the inline policies embedded in the specified IAM user. An IAM user can also have managed
        policies attached to it. To list the managed policies that are attached to a user, use ListAttachedUserPolicies.
        For more information about policies, see Managed policies and inline policies in the IAM User Guide. You can
        paginate the results using the MaxItems and Marker parameters. If there are no inline policies embedded with the
        specified user, the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListUserPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListUserPoliciesRequest | ActionListUserPoliciesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_user_policies_error_mapper,
            request_options=request_options,
        )

    async def put_user_policy(
        self,
        body: ActionPutUserPolicyRequest | ActionPutUserPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutUserPolicyErrorBody]:
        """Adds or updates an inline policy document that is embedded in the specified IAM user. An IAM user can also
        have a managed policy attached to it. To attach a managed policy to a user, use AttachUserPolicy . To create a
        new managed policy, use CreatePolicy . For information about policies, see Managed policies and inline policies
        in the IAM User Guide. For information about the maximum number of inline policies that you can embed in a user,
        see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use POST rather
        than GET when calling PutUserPolicy. For general information about using the Query API with IAM, see Making
        query requests in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutUserPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutUserPolicyRequest | ActionPutUserPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_user_policy_error_mapper,
            request_options=request_options,
        )
