<!-- Generated file — do not edit; regenerated with the SDK. -->

# DelegationRequestApi — operations

Accessor: `client.delegation_request_api` · Source: `amazon_iam/apis/delegation_request_api.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.delegation_request_api.accept_delegation_request

- **Route**: `POST /?Action=AcceptDelegationRequest`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_delegation_request(body: ActionAcceptDelegationRequestRequest | ActionAcceptDelegationRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AcceptDelegationRequestErrorBody]`
- **Error**: `AcceptDelegationRequestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAcceptDelegationRequestRequest` | `amazon_iam/models/action_accept_delegation_request_request.py` |
| `ActionAcceptDelegationRequestRequestDict` | `amazon_iam/models/action_accept_delegation_request_request.py` |
| `AcceptDelegationRequestErrorBody` | `amazon_iam/errors/accept_delegation_request_error.py` |

### client.delegation_request_api.associate_delegation_request

- **Route**: `POST /?Action=AssociateDelegationRequest`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_delegation_request(body: ActionAssociateDelegationRequestRequest | ActionAssociateDelegationRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateDelegationRequestErrorBody]`
- **Error**: `AssociateDelegationRequestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAssociateDelegationRequestRequest` | `amazon_iam/models/action_associate_delegation_request_request.py` |
| `ActionAssociateDelegationRequestRequestDict` | `amazon_iam/models/action_associate_delegation_request_request.py` |
| `AssociateDelegationRequestErrorBody` | `amazon_iam/errors/associate_delegation_request_error.py` |

### client.delegation_request_api.create_delegation_request

- **Route**: `POST /?Action=CreateDelegationRequest`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_delegation_request(body: ActionCreateDelegationRequestRequest | ActionCreateDelegationRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDelegationRequestErrorBody]`
- **Error**: `CreateDelegationRequestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateDelegationRequestRequest` | `amazon_iam/models/action_create_delegation_request_request.py` |
| `ActionCreateDelegationRequestRequestDict` | `amazon_iam/models/action_create_delegation_request_request.py` |
| `CreateDelegationRequestErrorBody` | `amazon_iam/errors/create_delegation_request_error.py` |

### client.delegation_request_api.get_delegation_request

- **Route**: `POST /?Action=GetDelegationRequest`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_delegation_request(body: ActionGetDelegationRequestRequest | ActionGetDelegationRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDelegationRequestErrorBody]`
- **Error**: `GetDelegationRequestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetDelegationRequestRequest` | `amazon_iam/models/action_get_delegation_request_request.py` |
| `ActionGetDelegationRequestRequestDict` | `amazon_iam/models/action_get_delegation_request_request.py` |
| `GetDelegationRequestErrorBody` | `amazon_iam/errors/get_delegation_request_error.py` |

### client.delegation_request_api.list_delegation_requests

- **Route**: `POST /?Action=ListDelegationRequests`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_delegation_requests(body: ActionListDelegationRequestsRequest | ActionListDelegationRequestsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDelegationRequestsErrorBody]`
- **Error**: `ListDelegationRequestsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListDelegationRequestsRequest` | `amazon_iam/models/action_list_delegation_requests_request.py` |
| `ActionListDelegationRequestsRequestDict` | `amazon_iam/models/action_list_delegation_requests_request.py` |
| `ListDelegationRequestsErrorBody` | `amazon_iam/errors/list_delegation_requests_error.py` |

### client.delegation_request_api.reject_delegation_request

- **Route**: `POST /?Action=RejectDelegationRequest`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reject_delegation_request(body: ActionRejectDelegationRequestRequest | ActionRejectDelegationRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RejectDelegationRequestErrorBody]`
- **Error**: `RejectDelegationRequestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRejectDelegationRequestRequest` | `amazon_iam/models/action_reject_delegation_request_request.py` |
| `ActionRejectDelegationRequestRequestDict` | `amazon_iam/models/action_reject_delegation_request_request.py` |
| `RejectDelegationRequestErrorBody` | `amazon_iam/errors/reject_delegation_request_error.py` |

### client.delegation_request_api.update_delegation_request

- **Route**: `POST /?Action=UpdateDelegationRequest`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_delegation_request(body: ActionUpdateDelegationRequestRequest | ActionUpdateDelegationRequestRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDelegationRequestErrorBody]`
- **Error**: `UpdateDelegationRequestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateDelegationRequestRequest` | `amazon_iam/models/action_update_delegation_request_request.py` |
| `ActionUpdateDelegationRequestRequestDict` | `amazon_iam/models/action_update_delegation_request_request.py` |
| `UpdateDelegationRequestErrorBody` | `amazon_iam/errors/update_delegation_request_error.py` |

