<!-- Generated file — do not edit; regenerated with the SDK. -->

# ServerCertificateApi — operations

Accessor: `client.server_certificate_api` · Source: `amazon_iam/apis/server_certificate_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.server_certificate_api.delete_server_certificate

- **Route**: `POST /?Action=DeleteServerCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_server_certificate(body: ActionDeleteServerCertificateRequest | ActionDeleteServerCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteServerCertificateErrorBody]`
- **Error**: `DeleteServerCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteServerCertificateRequest` | `amazon_iam/models/action_delete_server_certificate_request.py` |
| `ActionDeleteServerCertificateRequestDict` | `amazon_iam/models/action_delete_server_certificate_request.py` |
| `DeleteServerCertificateErrorBody` | `amazon_iam/errors/delete_server_certificate_error.py` |

### client.server_certificate_api.get_server_certificate

- **Route**: `POST /?Action=GetServerCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_server_certificate(body: ActionGetServerCertificateRequest | ActionGetServerCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetServerCertificateErrorBody]`
- **Error**: `GetServerCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetServerCertificateRequest` | `amazon_iam/models/action_get_server_certificate_request.py` |
| `ActionGetServerCertificateRequestDict` | `amazon_iam/models/action_get_server_certificate_request.py` |
| `GetServerCertificateErrorBody` | `amazon_iam/errors/get_server_certificate_error.py` |

### client.server_certificate_api.list_server_certificates

- **Route**: `POST /?Action=ListServerCertificates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_server_certificates(body: ActionListServerCertificatesRequest | ActionListServerCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListServerCertificatesErrorBody]`
- **Error**: `ListServerCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListServerCertificatesRequest` | `amazon_iam/models/action_list_server_certificates_request.py` |
| `ActionListServerCertificatesRequestDict` | `amazon_iam/models/action_list_server_certificates_request.py` |
| `ListServerCertificatesErrorBody` | `amazon_iam/errors/list_server_certificates_error.py` |

### client.server_certificate_api.tag_server_certificate

- **Route**: `POST /?Action=TagServerCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_server_certificate(body: ActionTagServerCertificateRequest | ActionTagServerCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagServerCertificateErrorBody]`
- **Error**: `TagServerCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTagServerCertificateRequest` | `amazon_iam/models/action_tag_server_certificate_request.py` |
| `ActionTagServerCertificateRequestDict` | `amazon_iam/models/action_tag_server_certificate_request.py` |
| `TagServerCertificateErrorBody` | `amazon_iam/errors/tag_server_certificate_error.py` |

### client.server_certificate_api.untag_server_certificate

- **Route**: `POST /?Action=UntagServerCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_server_certificate(body: ActionUntagServerCertificateRequest | ActionUntagServerCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagServerCertificateErrorBody]`
- **Error**: `UntagServerCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUntagServerCertificateRequest` | `amazon_iam/models/action_untag_server_certificate_request.py` |
| `ActionUntagServerCertificateRequestDict` | `amazon_iam/models/action_untag_server_certificate_request.py` |
| `UntagServerCertificateErrorBody` | `amazon_iam/errors/untag_server_certificate_error.py` |

### client.server_certificate_api.update_server_certificate

- **Route**: `POST /?Action=UpdateServerCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_server_certificate(body: ActionUpdateServerCertificateRequest | ActionUpdateServerCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateServerCertificateErrorBody]`
- **Error**: `UpdateServerCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateServerCertificateRequest` | `amazon_iam/models/action_update_server_certificate_request.py` |
| `ActionUpdateServerCertificateRequestDict` | `amazon_iam/models/action_update_server_certificate_request.py` |
| `UpdateServerCertificateErrorBody` | `amazon_iam/errors/update_server_certificate_error.py` |

