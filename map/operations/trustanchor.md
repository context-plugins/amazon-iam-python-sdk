<!-- Generated file — do not edit; regenerated with the SDK. -->

# Trustanchor — operations

Accessor: `client.trustanchor` · Source: `amazon_iam/apis/trustanchor.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.trustanchor.create_trust_anchor2

- **Route**: `POST /trustanchors`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def create_trust_anchor2(*, body: TrustanchorsRequest | TrustanchorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TrustAnchorDetailResponse`
- **Returns (raw)**: `ApiResult[TrustAnchorDetailResponse, CreateTrustAnchor2ErrorBody]`
- **Error**: `CreateTrustAnchor2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrustanchorsRequest` | `amazon_iam/models/trustanchors_request.py` |
| `TrustanchorsRequestDict` | `amazon_iam/models/trustanchors_request.py` |
| `TrustAnchorDetailResponse` | `amazon_iam/models/trust_anchor_detail_response.py` |
| `CreateTrustAnchor2ErrorBody` | `amazon_iam/errors/create_trust_anchor2_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.trustanchor.delete_trust_anchor

- **Route**: `DELETE /trustanchor/{trustAnchorId}`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def delete_trust_anchor(trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `trust_anchor_id`
- **Params**: `trust_anchor_id` — path `trustAnchorId`
- **Returns (parsed)**: `TrustAnchorDetailResponse`
- **Returns (raw)**: `ApiResult[TrustAnchorDetailResponse, DeleteTrustAnchorErrorBody]`
- **Error**: `DeleteTrustAnchorErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrustAnchorDetailResponse` | `amazon_iam/models/trust_anchor_detail_response.py` |
| `DeleteTrustAnchorErrorBody` | `amazon_iam/errors/delete_trust_anchor_error.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.trustanchor.get_trust_anchor

- **Route**: `GET /trustanchor/{trustAnchorId}`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def get_trust_anchor(trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `trust_anchor_id`
- **Params**: `trust_anchor_id` — path `trustAnchorId`
- **Returns (parsed)**: `TrustAnchorDetailResponse`
- **Returns (raw)**: `ApiResult[TrustAnchorDetailResponse, GetTrustAnchorErrorBody]`
- **Error**: `GetTrustAnchorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrustAnchorDetailResponse` | `amazon_iam/models/trust_anchor_detail_response.py` |
| `GetTrustAnchorErrorBody` | `amazon_iam/errors/get_trust_anchor_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.trustanchor.list_trust_anchors2

- **Route**: `GET /trustanchors`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def list_trust_anchors2(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `page_size` — query `pageSize`
- **Returns (parsed)**: `ListTrustAnchorsResponse`
- **Returns (raw)**: `ApiResult[ListTrustAnchorsResponse, ListTrustAnchors2ErrorBody]`
- **Error**: `ListTrustAnchors2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTrustAnchorsResponse` | `amazon_iam/models/list_trust_anchors_response.py` |
| `ListTrustAnchors2ErrorBody` | `amazon_iam/errors/list_trust_anchors2_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.trustanchor.update_trust_anchor

- **Route**: `PATCH /trustanchor/{trustAnchorId}`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def update_trust_anchor(trust_anchor_id: str, *, body: TrustanchorRequest | TrustanchorRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `trust_anchor_id`
- **Params**: `trust_anchor_id` — path `trustAnchorId` · `body` — JSON body
- **Returns (parsed)**: `TrustAnchorDetailResponse`
- **Returns (raw)**: `ApiResult[TrustAnchorDetailResponse, UpdateTrustAnchorErrorBody]`
- **Error**: `UpdateTrustAnchorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrustanchorRequest` | `amazon_iam/models/trustanchor_request.py` |
| `TrustanchorRequestDict` | `amazon_iam/models/trustanchor_request.py` |
| `TrustAnchorDetailResponse` | `amazon_iam/models/trust_anchor_detail_response.py` |
| `UpdateTrustAnchorErrorBody` | `amazon_iam/errors/update_trust_anchor_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

