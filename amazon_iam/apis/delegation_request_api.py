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
from ..errors.accept_delegation_request_error import (
    AcceptDelegationRequestErrorBody,
    accept_delegation_request_error_mapper,
)
from ..errors.associate_delegation_request_error import (
    AssociateDelegationRequestErrorBody,
    associate_delegation_request_error_mapper,
)
from ..errors.create_delegation_request_error import (
    CreateDelegationRequestErrorBody,
    create_delegation_request_error_mapper,
)
from ..errors.get_delegation_request_error import GetDelegationRequestErrorBody, get_delegation_request_error_mapper
from ..errors.list_delegation_requests_error import (
    ListDelegationRequestsErrorBody,
    list_delegation_requests_error_mapper,
)
from ..errors.reject_delegation_request_error import (
    RejectDelegationRequestErrorBody,
    reject_delegation_request_error_mapper,
)
from ..errors.update_delegation_request_error import (
    UpdateDelegationRequestErrorBody,
    update_delegation_request_error_mapper,
)
from ..models.action_accept_delegation_request_request import (
    ActionAcceptDelegationRequestRequest,
    ActionAcceptDelegationRequestRequestDict,
)
from ..models.action_associate_delegation_request_request import (
    ActionAssociateDelegationRequestRequest,
    ActionAssociateDelegationRequestRequestDict,
)
from ..models.action_create_delegation_request_request import (
    ActionCreateDelegationRequestRequest,
    ActionCreateDelegationRequestRequestDict,
)
from ..models.action_get_delegation_request_request import (
    ActionGetDelegationRequestRequest,
    ActionGetDelegationRequestRequestDict,
)
from ..models.action_list_delegation_requests_request import (
    ActionListDelegationRequestsRequest,
    ActionListDelegationRequestsRequestDict,
)
from ..models.action_reject_delegation_request_request import (
    ActionRejectDelegationRequestRequest,
    ActionRejectDelegationRequestRequestDict,
)
from ..models.action_update_delegation_request_request import (
    ActionUpdateDelegationRequestRequest,
    ActionUpdateDelegationRequestRequestDict,
)
from ..server.server import Server


class DelegationRequestApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DelegationRequestApiWithRawResponse(client, server, auth)

    def accept_delegation_request(
        self,
        body: ActionAcceptDelegationRequestRequest | ActionAcceptDelegationRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a delegation request, granting the requested temporary access. Once the delegation request is
        accepted, it is eligible to send the exchange token to the partner. The SendDelegationToken API has to be
        explicitly called to send the delegation token. At the time of acceptance, IAM records the details and the state
        of the identity that called this API. This is the identity that gets mapped to the delegated credential. An
        accepted request may be rejected before the exchange token is sent to the partner.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException NoSuchEntityException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.accept_delegation_request(body, request_options=request_options))

    def associate_delegation_request(
        self,
        body: ActionAssociateDelegationRequestRequest | ActionAssociateDelegationRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a delegation request with the current identity. If the partner that created the delegation request
        has specified the owner account during creation, only an identity from that owner account can call the
        AssociateDelegationRequest API for the specified delegation request. Once the AssociateDelegationRequest API
        call is successful, the ARN of the current calling identity will be stored as the ownerId of the request. If the
        partner that created the delegation request has not specified the owner account during creation, any caller from
        any account can call the AssociateDelegationRequest API for the delegation request. Once this API call is
        successful, the ARN of the current calling identity will be stored as the ownerId and the Amazon Web Services
        account ID of the current calling identity will be stored as the ownerAccount of the request. For more details,
        see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_delegation_request(body, request_options=request_options))

    def create_delegation_request(
        self,
        body: ActionCreateDelegationRequestRequest | ActionCreateDelegationRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IAM delegation request for temporary access delegation. This API is not available for general use.
        In order to use this API, a caller first need to go through an onboarding process described in the partner
        onboarding documentation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_delegation_request(body, request_options=request_options))

    def get_delegation_request(
        self,
        body: ActionGetDelegationRequestRequest | ActionGetDelegationRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about a specific delegation request. If a delegation request has no owner or owner
        account, GetDelegationRequest for that delegation request can be called by any account. If the owner account is
        assigned but there is no owner id, only identities within that owner account can call GetDelegationRequest for
        the delegation request. Once the delegation request is fully owned, the owner of the request gets a default
        permission to get that delegation request. For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_delegation_request(body, request_options=request_options))

    def list_delegation_requests(
        self,
        body: ActionListDelegationRequestsRequest | ActionListDelegationRequestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists delegation requests based on the specified criteria. If a delegation request has no owner, even if it
        is assigned to a specific account, it will not be part of the ListDelegationRequests output for that account.
        For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_delegation_requests(body, request_options=request_options))

    def reject_delegation_request(
        self,
        body: ActionRejectDelegationRequestRequest | ActionRejectDelegationRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a delegation request, denying the requested temporary access. Once a request is rejected, it cannot
        be accepted or updated later. Rejected requests expire after 7 days. When rejecting a request, an optional
        explanation can be added using the Notes request parameter. For more details, see Managing Permissions for
        Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reject_delegation_request(body, request_options=request_options))

    def update_delegation_request(
        self,
        body: ActionUpdateDelegationRequestRequest | ActionUpdateDelegationRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing delegation request with additional information. When the delegation request is updated,
        it reaches the PENDING_APPROVAL state. Once a delegation request has an owner, that owner gets a default
        permission to update the delegation request. For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_delegation_request(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DelegationRequestApiWithRawResponse:
        return self._with_raw_response


class AsyncDelegationRequestApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDelegationRequestApiWithRawResponse(client, server, auth)

    async def accept_delegation_request(
        self,
        body: ActionAcceptDelegationRequestRequest | ActionAcceptDelegationRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a delegation request, granting the requested temporary access. Once the delegation request is
        accepted, it is eligible to send the exchange token to the partner. The SendDelegationToken API has to be
        explicitly called to send the delegation token. At the time of acceptance, IAM records the details and the state
        of the identity that called this API. This is the identity that gets mapped to the delegated credential. An
        accepted request may be rejected before the exchange token is sent to the partner.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException NoSuchEntityException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.accept_delegation_request(body, request_options=request_options))

    async def associate_delegation_request(
        self,
        body: ActionAssociateDelegationRequestRequest | ActionAssociateDelegationRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a delegation request with the current identity. If the partner that created the delegation request
        has specified the owner account during creation, only an identity from that owner account can call the
        AssociateDelegationRequest API for the specified delegation request. Once the AssociateDelegationRequest API
        call is successful, the ARN of the current calling identity will be stored as the ownerId of the request. If the
        partner that created the delegation request has not specified the owner account during creation, any caller from
        any account can call the AssociateDelegationRequest API for the delegation request. Once this API call is
        successful, the ARN of the current calling identity will be stored as the ownerId and the Amazon Web Services
        account ID of the current calling identity will be stored as the ownerAccount of the request. For more details,
        see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.associate_delegation_request(body, request_options=request_options))

    async def create_delegation_request(
        self,
        body: ActionCreateDelegationRequestRequest | ActionCreateDelegationRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IAM delegation request for temporary access delegation. This API is not available for general use.
        In order to use this API, a caller first need to go through an onboarding process described in the partner
        onboarding documentation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_delegation_request(body, request_options=request_options))

    async def get_delegation_request(
        self,
        body: ActionGetDelegationRequestRequest | ActionGetDelegationRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about a specific delegation request. If a delegation request has no owner or owner
        account, GetDelegationRequest for that delegation request can be called by any account. If the owner account is
        assigned but there is no owner id, only identities within that owner account can call GetDelegationRequest for
        the delegation request. Once the delegation request is fully owned, the owner of the request gets a default
        permission to get that delegation request. For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_delegation_request(body, request_options=request_options))

    async def list_delegation_requests(
        self,
        body: ActionListDelegationRequestsRequest | ActionListDelegationRequestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists delegation requests based on the specified criteria. If a delegation request has no owner, even if it
        is assigned to a specific account, it will not be part of the ListDelegationRequests output for that account.
        For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_delegation_requests(body, request_options=request_options))

    async def reject_delegation_request(
        self,
        body: ActionRejectDelegationRequestRequest | ActionRejectDelegationRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Rejects a delegation request, denying the requested temporary access. Once a request is rejected, it cannot
        be accepted or updated later. Rejected requests expire after 7 days. When rejecting a request, an optional
        explanation can be added using the Notes request parameter. For more details, see Managing Permissions for
        Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reject_delegation_request(body, request_options=request_options))

    async def update_delegation_request(
        self,
        body: ActionUpdateDelegationRequestRequest | ActionUpdateDelegationRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing delegation request with additional information. When the delegation request is updated,
        it reaches the PENDING_APPROVAL state. Once a delegation request has an owner, that owner gets a default
        permission to update the delegation request. For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_delegation_request(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDelegationRequestApiWithRawResponse:
        return self._with_raw_response


class DelegationRequestApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_delegation_request(
        self,
        body: ActionAcceptDelegationRequestRequest | ActionAcceptDelegationRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcceptDelegationRequestErrorBody]:
        """Accepts a delegation request, granting the requested temporary access. Once the delegation request is
        accepted, it is eligible to send the exchange token to the partner. The SendDelegationToken API has to be
        explicitly called to send the delegation token. At the time of acceptance, IAM records the details and the state
        of the identity that called this API. This is the identity that gets mapped to the delegated credential. An
        accepted request may be rejected before the exchange token is sent to the partner.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptDelegationRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAcceptDelegationRequestRequest | ActionAcceptDelegationRequestRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=accept_delegation_request_error_mapper,
            request_options=request_options,
        )

    def associate_delegation_request(
        self,
        body: ActionAssociateDelegationRequestRequest | ActionAssociateDelegationRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateDelegationRequestErrorBody]:
        """Associates a delegation request with the current identity. If the partner that created the delegation request
        has specified the owner account during creation, only an identity from that owner account can call the
        AssociateDelegationRequest API for the specified delegation request. Once the AssociateDelegationRequest API
        call is successful, the ARN of the current calling identity will be stored as the ownerId of the request. If the
        partner that created the delegation request has not specified the owner account during creation, any caller from
        any account can call the AssociateDelegationRequest API for the delegation request. Once this API call is
        successful, the ARN of the current calling identity will be stored as the ownerId and the Amazon Web Services
        account ID of the current calling identity will be stored as the ownerAccount of the request. For more details,
        see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateDelegationRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateDelegationRequestRequest | ActionAssociateDelegationRequestRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_delegation_request_error_mapper,
            request_options=request_options,
        )

    def create_delegation_request(
        self,
        body: ActionCreateDelegationRequestRequest | ActionCreateDelegationRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDelegationRequestErrorBody]:
        """Creates an IAM delegation request for temporary access delegation. This API is not available for general use.
        In order to use this API, a caller first need to go through an onboarding process described in the partner
        onboarding documentation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDelegationRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateDelegationRequestRequest | ActionCreateDelegationRequestRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_delegation_request_error_mapper,
            request_options=request_options,
        )

    def get_delegation_request(
        self,
        body: ActionGetDelegationRequestRequest | ActionGetDelegationRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDelegationRequestErrorBody]:
        """Retrieves information about a specific delegation request. If a delegation request has no owner or owner
        account, GetDelegationRequest for that delegation request can be called by any account. If the owner account is
        assigned but there is no owner id, only identities within that owner account can call GetDelegationRequest for
        the delegation request. Once the delegation request is fully owned, the owner of the request gets a default
        permission to get that delegation request. For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetDelegationRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetDelegationRequestRequest | ActionGetDelegationRequestRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_delegation_request_error_mapper,
            request_options=request_options,
        )

    def list_delegation_requests(
        self,
        body: ActionListDelegationRequestsRequest | ActionListDelegationRequestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDelegationRequestsErrorBody]:
        """Lists delegation requests based on the specified criteria. If a delegation request has no owner, even if it
        is assigned to a specific account, it will not be part of the ListDelegationRequests output for that account.
        For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListDelegationRequests"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListDelegationRequestsRequest | ActionListDelegationRequestsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_delegation_requests_error_mapper,
            request_options=request_options,
        )

    def reject_delegation_request(
        self,
        body: ActionRejectDelegationRequestRequest | ActionRejectDelegationRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RejectDelegationRequestErrorBody]:
        """Rejects a delegation request, denying the requested temporary access. Once a request is rejected, it cannot
        be accepted or updated later. Rejected requests expire after 7 days. When rejecting a request, an optional
        explanation can be added using the Notes request parameter. For more details, see Managing Permissions for
        Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectDelegationRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRejectDelegationRequestRequest | ActionRejectDelegationRequestRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reject_delegation_request_error_mapper,
            request_options=request_options,
        )

    def update_delegation_request(
        self,
        body: ActionUpdateDelegationRequestRequest | ActionUpdateDelegationRequestRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDelegationRequestErrorBody]:
        """Updates an existing delegation request with additional information. When the delegation request is updated,
        it reaches the PENDING_APPROVAL state. Once a delegation request has an owner, that owner gets a default
        permission to update the delegation request. For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateDelegationRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateDelegationRequestRequest | ActionUpdateDelegationRequestRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_delegation_request_error_mapper,
            request_options=request_options,
        )


class AsyncDelegationRequestApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_delegation_request(
        self,
        body: ActionAcceptDelegationRequestRequest | ActionAcceptDelegationRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcceptDelegationRequestErrorBody]:
        """Accepts a delegation request, granting the requested temporary access. Once the delegation request is
        accepted, it is eligible to send the exchange token to the partner. The SendDelegationToken API has to be
        explicitly called to send the delegation token. At the time of acceptance, IAM records the details and the state
        of the identity that called this API. This is the identity that gets mapped to the delegated credential. An
        accepted request may be rejected before the exchange token is sent to the partner.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptDelegationRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAcceptDelegationRequestRequest | ActionAcceptDelegationRequestRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=accept_delegation_request_error_mapper,
            request_options=request_options,
        )

    async def associate_delegation_request(
        self,
        body: ActionAssociateDelegationRequestRequest | ActionAssociateDelegationRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateDelegationRequestErrorBody]:
        """Associates a delegation request with the current identity. If the partner that created the delegation request
        has specified the owner account during creation, only an identity from that owner account can call the
        AssociateDelegationRequest API for the specified delegation request. Once the AssociateDelegationRequest API
        call is successful, the ARN of the current calling identity will be stored as the ownerId of the request. If the
        partner that created the delegation request has not specified the owner account during creation, any caller from
        any account can call the AssociateDelegationRequest API for the delegation request. Once this API call is
        successful, the ARN of the current calling identity will be stored as the ownerId and the Amazon Web Services
        account ID of the current calling identity will be stored as the ownerAccount of the request. For more details,
        see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateDelegationRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateDelegationRequestRequest | ActionAssociateDelegationRequestRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_delegation_request_error_mapper,
            request_options=request_options,
        )

    async def create_delegation_request(
        self,
        body: ActionCreateDelegationRequestRequest | ActionCreateDelegationRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDelegationRequestErrorBody]:
        """Creates an IAM delegation request for temporary access delegation. This API is not available for general use.
        In order to use this API, a caller first need to go through an onboarding process described in the partner
        onboarding documentation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDelegationRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateDelegationRequestRequest | ActionCreateDelegationRequestRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_delegation_request_error_mapper,
            request_options=request_options,
        )

    async def get_delegation_request(
        self,
        body: ActionGetDelegationRequestRequest | ActionGetDelegationRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDelegationRequestErrorBody]:
        """Retrieves information about a specific delegation request. If a delegation request has no owner or owner
        account, GetDelegationRequest for that delegation request can be called by any account. If the owner account is
        assigned but there is no owner id, only identities within that owner account can call GetDelegationRequest for
        the delegation request. Once the delegation request is fully owned, the owner of the request gets a default
        permission to get that delegation request. For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetDelegationRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetDelegationRequestRequest | ActionGetDelegationRequestRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_delegation_request_error_mapper,
            request_options=request_options,
        )

    async def list_delegation_requests(
        self,
        body: ActionListDelegationRequestsRequest | ActionListDelegationRequestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDelegationRequestsErrorBody]:
        """Lists delegation requests based on the specified criteria. If a delegation request has no owner, even if it
        is assigned to a specific account, it will not be part of the ListDelegationRequests output for that account.
        For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListDelegationRequests"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListDelegationRequestsRequest | ActionListDelegationRequestsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_delegation_requests_error_mapper,
            request_options=request_options,
        )

    async def reject_delegation_request(
        self,
        body: ActionRejectDelegationRequestRequest | ActionRejectDelegationRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RejectDelegationRequestErrorBody]:
        """Rejects a delegation request, denying the requested temporary access. Once a request is rejected, it cannot
        be accepted or updated later. Rejected requests expire after 7 days. When rejecting a request, an optional
        explanation can be added using the Notes request parameter. For more details, see Managing Permissions for
        Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RejectDelegationRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRejectDelegationRequestRequest | ActionRejectDelegationRequestRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reject_delegation_request_error_mapper,
            request_options=request_options,
        )

    async def update_delegation_request(
        self,
        body: ActionUpdateDelegationRequestRequest | ActionUpdateDelegationRequestRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDelegationRequestErrorBody]:
        """Updates an existing delegation request with additional information. When the delegation request is updated,
        it reaches the PENDING_APPROVAL state. Once a delegation request has an owner, that owner gets a default
        permission to update the delegation request. For more details, see Managing Permissions for Delegation Requests.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateDelegationRequest"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateDelegationRequestRequest | ActionUpdateDelegationRequestRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_delegation_request_error_mapper,
            request_options=request_options,
        )
