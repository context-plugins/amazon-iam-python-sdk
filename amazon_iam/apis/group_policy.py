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
from ..errors.attach_group_policy_error import AttachGroupPolicyErrorBody, attach_group_policy_error_mapper
from ..errors.delete_group_policy_error import DeleteGroupPolicyErrorBody, delete_group_policy_error_mapper
from ..errors.detach_group_policy_error import DetachGroupPolicyErrorBody, detach_group_policy_error_mapper
from ..errors.get_group_policy_error import GetGroupPolicyErrorBody, get_group_policy_error_mapper
from ..errors.list_group_policies_error import ListGroupPoliciesErrorBody, list_group_policies_error_mapper
from ..errors.put_group_policy_error import PutGroupPolicyErrorBody, put_group_policy_error_mapper
from ..models.action_attach_group_policy_request import (
    ActionAttachGroupPolicyRequest,
    ActionAttachGroupPolicyRequestDict,
)
from ..models.action_delete_group_policy_request import (
    ActionDeleteGroupPolicyRequest,
    ActionDeleteGroupPolicyRequestDict,
)
from ..models.action_detach_group_policy_request import (
    ActionDetachGroupPolicyRequest,
    ActionDetachGroupPolicyRequestDict,
)
from ..models.action_get_group_policy_request import ActionGetGroupPolicyRequest, ActionGetGroupPolicyRequestDict
from ..models.action_list_group_policies_request import (
    ActionListGroupPoliciesRequest,
    ActionListGroupPoliciesRequestDict,
)
from ..models.action_put_group_policy_request import ActionPutGroupPolicyRequest, ActionPutGroupPolicyRequestDict
from ..server.server import Server


class GroupPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GroupPolicyWithRawResponse(client, server, auth)

    def attach_group_policy(
        self,
        body: ActionAttachGroupPolicyRequest | ActionAttachGroupPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified managed policy to the specified IAM group. You use this operation to attach a managed
        policy to a group. To embed an inline policy in a group, use PutGroupPolicy . As a best practice, you can
        validate your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more
        information about policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; PolicyNotAttachableException LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.attach_group_policy(body, request_options=request_options))

    def delete_group_policy(
        self,
        body: ActionDeleteGroupPolicyRequest | ActionDeleteGroupPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified inline policy that is embedded in the specified IAM group. A group can also have
        managed policies attached to it. To detach a managed policy from a group, use DetachGroupPolicy. For more
        information about policies, refer to Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_group_policy(body, request_options=request_options))

    def detach_group_policy(
        self,
        body: ActionDetachGroupPolicyRequest | ActionDetachGroupPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified managed policy from the specified IAM group. A group can also have inline policies
        embedded with it. To delete an inline policy, use DeleteGroupPolicy. For information about policies, see Managed
        policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.detach_group_policy(body, request_options=request_options))

    def get_group_policy(
        self,
        body: ActionGetGroupPolicyRequest | ActionGetGroupPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the specified inline policy document that is embedded in the specified IAM group. Policies returned
        by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the
        policy back to plain JSON text. For example, if you use Java, you can use the decode method of the
        java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and
        some SDKs do this decoding automatically. An IAM group can also have managed policies attached to it. To
        retrieve a managed policy document that is attached to a group, use GetPolicy to determine the policy's default
        version, then use GetPolicyVersion to retrieve the policy document. For more information about policies, see
        Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_group_policy(body, request_options=request_options))

    def list_group_policies(
        self,
        body: ActionListGroupPoliciesRequest | ActionListGroupPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the names of the inline policies that are embedded in the specified IAM group. An IAM group can also
        have managed policies attached to it. To list the managed policies that are attached to a group, use
        ListAttachedGroupPolicies. For more information about policies, see Managed policies and inline policies in the
        IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. If there are no inline
        policies embedded with the specified group, the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_group_policies(body, request_options=request_options))

    def put_group_policy(
        self,
        body: ActionPutGroupPolicyRequest | ActionPutGroupPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates an inline policy document that is embedded in the specified IAM group. A user can also have
        managed policies attached to it. To attach a managed policy to a group, use AttachGroupPolicy . To create a new
        managed policy, use CreatePolicy . For information about policies, see Managed policies and inline policies in
        the IAM User Guide. For information about the maximum number of inline policies that you can embed in a group,
        see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use POST rather
        than GET when calling PutGroupPolicy. For general information about using the Query API with IAM, see Making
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
        return unwrap(self._with_raw_response.put_group_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> GroupPolicyWithRawResponse:
        return self._with_raw_response


class AsyncGroupPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGroupPolicyWithRawResponse(client, server, auth)

    async def attach_group_policy(
        self,
        body: ActionAttachGroupPolicyRequest | ActionAttachGroupPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified managed policy to the specified IAM group. You use this operation to attach a managed
        policy to a group. To embed an inline policy in a group, use PutGroupPolicy . As a best practice, you can
        validate your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more
        information about policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException; PolicyNotAttachableException LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.attach_group_policy(body, request_options=request_options))

    async def delete_group_policy(
        self,
        body: ActionDeleteGroupPolicyRequest | ActionDeleteGroupPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified inline policy that is embedded in the specified IAM group. A group can also have
        managed policies attached to it. To detach a managed policy from a group, use DetachGroupPolicy. For more
        information about policies, refer to Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_group_policy(body, request_options=request_options))

    async def detach_group_policy(
        self,
        body: ActionDetachGroupPolicyRequest | ActionDetachGroupPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified managed policy from the specified IAM group. A group can also have inline policies
        embedded with it. To delete an inline policy, use DeleteGroupPolicy. For information about policies, see Managed
        policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.detach_group_policy(body, request_options=request_options))

    async def get_group_policy(
        self,
        body: ActionGetGroupPolicyRequest | ActionGetGroupPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the specified inline policy document that is embedded in the specified IAM group. Policies returned
        by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the
        policy back to plain JSON text. For example, if you use Java, you can use the decode method of the
        java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and
        some SDKs do this decoding automatically. An IAM group can also have managed policies attached to it. To
        retrieve a managed policy document that is attached to a group, use GetPolicy to determine the policy's default
        version, then use GetPolicyVersion to retrieve the policy document. For more information about policies, see
        Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_group_policy(body, request_options=request_options))

    async def list_group_policies(
        self,
        body: ActionListGroupPoliciesRequest | ActionListGroupPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the names of the inline policies that are embedded in the specified IAM group. An IAM group can also
        have managed policies attached to it. To list the managed policies that are attached to a group, use
        ListAttachedGroupPolicies. For more information about policies, see Managed policies and inline policies in the
        IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. If there are no inline
        policies embedded with the specified group, the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_group_policies(body, request_options=request_options))

    async def put_group_policy(
        self,
        body: ActionPutGroupPolicyRequest | ActionPutGroupPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates an inline policy document that is embedded in the specified IAM group. A user can also have
        managed policies attached to it. To attach a managed policy to a group, use AttachGroupPolicy . To create a new
        managed policy, use CreatePolicy . For information about policies, see Managed policies and inline policies in
        the IAM User Guide. For information about the maximum number of inline policies that you can embed in a group,
        see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use POST rather
        than GET when calling PutGroupPolicy. For general information about using the Query API with IAM, see Making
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
        return unwrap(await self._with_raw_response.put_group_policy(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGroupPolicyWithRawResponse:
        return self._with_raw_response


class GroupPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_group_policy(
        self,
        body: ActionAttachGroupPolicyRequest | ActionAttachGroupPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachGroupPolicyErrorBody]:
        """Attaches the specified managed policy to the specified IAM group. You use this operation to attach a managed
        policy to a group. To embed an inline policy in a group, use PutGroupPolicy . As a best practice, you can
        validate your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more
        information about policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachGroupPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachGroupPolicyRequest | ActionAttachGroupPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_group_policy_error_mapper,
            request_options=request_options,
        )

    def delete_group_policy(
        self,
        body: ActionDeleteGroupPolicyRequest | ActionDeleteGroupPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGroupPolicyErrorBody]:
        """Deletes the specified inline policy that is embedded in the specified IAM group. A group can also have
        managed policies attached to it. To detach a managed policy from a group, use DetachGroupPolicy. For more
        information about policies, refer to Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteGroupPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteGroupPolicyRequest | ActionDeleteGroupPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_group_policy_error_mapper,
            request_options=request_options,
        )

    def detach_group_policy(
        self,
        body: ActionDetachGroupPolicyRequest | ActionDetachGroupPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachGroupPolicyErrorBody]:
        """Removes the specified managed policy from the specified IAM group. A group can also have inline policies
        embedded with it. To delete an inline policy, use DeleteGroupPolicy. For information about policies, see Managed
        policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachGroupPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachGroupPolicyRequest | ActionDetachGroupPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_group_policy_error_mapper,
            request_options=request_options,
        )

    def get_group_policy(
        self,
        body: ActionGetGroupPolicyRequest | ActionGetGroupPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetGroupPolicyErrorBody]:
        """Retrieves the specified inline policy document that is embedded in the specified IAM group. Policies returned
        by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the
        policy back to plain JSON text. For example, if you use Java, you can use the decode method of the
        java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and
        some SDKs do this decoding automatically. An IAM group can also have managed policies attached to it. To
        retrieve a managed policy document that is attached to a group, use GetPolicy to determine the policy's default
        version, then use GetPolicyVersion to retrieve the policy document. For more information about policies, see
        Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetGroupPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetGroupPolicyRequest | ActionGetGroupPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_group_policy_error_mapper,
            request_options=request_options,
        )

    def list_group_policies(
        self,
        body: ActionListGroupPoliciesRequest | ActionListGroupPoliciesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGroupPoliciesErrorBody]:
        """Lists the names of the inline policies that are embedded in the specified IAM group. An IAM group can also
        have managed policies attached to it. To list the managed policies that are attached to a group, use
        ListAttachedGroupPolicies. For more information about policies, see Managed policies and inline policies in the
        IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. If there are no inline
        policies embedded with the specified group, the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListGroupPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListGroupPoliciesRequest | ActionListGroupPoliciesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_group_policies_error_mapper,
            request_options=request_options,
        )

    def put_group_policy(
        self,
        body: ActionPutGroupPolicyRequest | ActionPutGroupPolicyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutGroupPolicyErrorBody]:
        """Adds or updates an inline policy document that is embedded in the specified IAM group. A user can also have
        managed policies attached to it. To attach a managed policy to a group, use AttachGroupPolicy . To create a new
        managed policy, use CreatePolicy . For information about policies, see Managed policies and inline policies in
        the IAM User Guide. For information about the maximum number of inline policies that you can embed in a group,
        see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use POST rather
        than GET when calling PutGroupPolicy. For general information about using the Query API with IAM, see Making
        query requests in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutGroupPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutGroupPolicyRequest | ActionPutGroupPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_group_policy_error_mapper,
            request_options=request_options,
        )


class AsyncGroupPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_group_policy(
        self,
        body: ActionAttachGroupPolicyRequest | ActionAttachGroupPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachGroupPolicyErrorBody]:
        """Attaches the specified managed policy to the specified IAM group. You use this operation to attach a managed
        policy to a group. To embed an inline policy in a group, use PutGroupPolicy . As a best practice, you can
        validate your IAM policies. To learn more, see Validating IAM policies in the IAM User Guide. For more
        information about policies, see Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AttachGroupPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAttachGroupPolicyRequest | ActionAttachGroupPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_group_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_group_policy(
        self,
        body: ActionDeleteGroupPolicyRequest | ActionDeleteGroupPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGroupPolicyErrorBody]:
        """Deletes the specified inline policy that is embedded in the specified IAM group. A group can also have
        managed policies attached to it. To detach a managed policy from a group, use DetachGroupPolicy. For more
        information about policies, refer to Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteGroupPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteGroupPolicyRequest | ActionDeleteGroupPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_group_policy_error_mapper,
            request_options=request_options,
        )

    async def detach_group_policy(
        self,
        body: ActionDetachGroupPolicyRequest | ActionDetachGroupPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachGroupPolicyErrorBody]:
        """Removes the specified managed policy from the specified IAM group. A group can also have inline policies
        embedded with it. To delete an inline policy, use DeleteGroupPolicy. For information about policies, see Managed
        policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DetachGroupPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDetachGroupPolicyRequest | ActionDetachGroupPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_group_policy_error_mapper,
            request_options=request_options,
        )

    async def get_group_policy(
        self,
        body: ActionGetGroupPolicyRequest | ActionGetGroupPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetGroupPolicyErrorBody]:
        """Retrieves the specified inline policy document that is embedded in the specified IAM group. Policies returned
        by this operation are URL-encoded compliant with RFC 3986. You can use a URL decoding method to convert the
        policy back to plain JSON text. For example, if you use Java, you can use the decode method of the
        java.net.URLDecoder utility class in the Java SDK. Other languages and SDKs provide similar functionality, and
        some SDKs do this decoding automatically. An IAM group can also have managed policies attached to it. To
        retrieve a managed policy document that is attached to a group, use GetPolicy to determine the policy's default
        version, then use GetPolicyVersion to retrieve the policy document. For more information about policies, see
        Managed policies and inline policies in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetGroupPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetGroupPolicyRequest | ActionGetGroupPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_group_policy_error_mapper,
            request_options=request_options,
        )

    async def list_group_policies(
        self,
        body: ActionListGroupPoliciesRequest | ActionListGroupPoliciesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGroupPoliciesErrorBody]:
        """Lists the names of the inline policies that are embedded in the specified IAM group. An IAM group can also
        have managed policies attached to it. To list the managed policies that are attached to a group, use
        ListAttachedGroupPolicies. For more information about policies, see Managed policies and inline policies in the
        IAM User Guide. You can paginate the results using the MaxItems and Marker parameters. If there are no inline
        policies embedded with the specified group, the operation returns an empty list.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListGroupPolicies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListGroupPoliciesRequest | ActionListGroupPoliciesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_group_policies_error_mapper,
            request_options=request_options,
        )

    async def put_group_policy(
        self,
        body: ActionPutGroupPolicyRequest | ActionPutGroupPolicyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutGroupPolicyErrorBody]:
        """Adds or updates an inline policy document that is embedded in the specified IAM group. A user can also have
        managed policies attached to it. To attach a managed policy to a group, use AttachGroupPolicy . To create a new
        managed policy, use CreatePolicy . For information about policies, see Managed policies and inline policies in
        the IAM User Guide. For information about the maximum number of inline policies that you can embed in a group,
        see IAM and STS quotas in the IAM User Guide. Because policy documents can be large, you should use POST rather
        than GET when calling PutGroupPolicy. For general information about using the Query API with IAM, see Making
        query requests in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PutGroupPolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionPutGroupPolicyRequest | ActionPutGroupPolicyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_group_policy_error_mapper,
            request_options=request_options,
        )
