<!-- Generated file — do not edit; regenerated with the SDK. -->

# Crl — operations

Accessor: `client.crl` · Source: `amazon_iam/apis/crl.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.crl.delete_crl

- **Route**: `DELETE /crl/{crlId}`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def delete_crl(crl_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `crl_id`
- **Params**: `crl_id` — path `crlId`
- **Returns (parsed)**: `CrlDetailResponse`
- **Returns (raw)**: `ApiResult[CrlDetailResponse, DeleteCrlErrorBody]`
- **Error**: `DeleteCrlErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrlDetailResponse` | `amazon_iam/models/crl_detail_response.py` |
| `DeleteCrlErrorBody` | `amazon_iam/errors/delete_crl_error.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.crl.get_crl

- **Route**: `GET /crl/{crlId}`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def get_crl(crl_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `crl_id`
- **Params**: `crl_id` — path `crlId`
- **Returns (parsed)**: `CrlDetailResponse`
- **Returns (raw)**: `ApiResult[CrlDetailResponse, GetCrlErrorBody]`
- **Error**: `GetCrlErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrlDetailResponse` | `amazon_iam/models/crl_detail_response.py` |
| `GetCrlErrorBody` | `amazon_iam/errors/get_crl_error.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.crl.import_crl

- **Route**: `POST /crls`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def import_crl(*, body: CrlsRequest | CrlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CrlDetailResponse`
- **Returns (raw)**: `ApiResult[CrlDetailResponse, ImportCrlErrorBody]`
- **Error**: `ImportCrlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrlsRequest` | `amazon_iam/models/crls_request.py` |
| `CrlsRequestDict` | `amazon_iam/models/crls_request.py` |
| `CrlDetailResponse` | `amazon_iam/models/crl_detail_response.py` |
| `ImportCrlErrorBody` | `amazon_iam/errors/import_crl_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.crl.list_crls

- **Route**: `GET /crls`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def list_crls(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `page_size` — query `pageSize`
- **Returns (parsed)**: `ListCrlsResponse`
- **Returns (raw)**: `ApiResult[ListCrlsResponse, ListCrlsErrorBody]`
- **Error**: `ListCrlsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCrlsResponse` | `amazon_iam/models/list_crls_response.py` |
| `ListCrlsErrorBody` | `amazon_iam/errors/list_crls_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.crl.update_crl

- **Route**: `PATCH /crl/{crlId}`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def update_crl(crl_id: str, *, body: CrlRequest | CrlRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `crl_id`
- **Params**: `crl_id` — path `crlId` · `body` — JSON body
- **Returns (parsed)**: `CrlDetailResponse`
- **Returns (raw)**: `ApiResult[CrlDetailResponse, UpdateCrlErrorBody]`
- **Error**: `UpdateCrlErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrlRequest` | `amazon_iam/models/crl_request.py` |
| `CrlRequestDict` | `amazon_iam/models/crl_request.py` |
| `CrlDetailResponse` | `amazon_iam/models/crl_detail_response.py` |
| `UpdateCrlErrorBody` | `amazon_iam/errors/update_crl_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

