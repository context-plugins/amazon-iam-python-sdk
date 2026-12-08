<!-- Generated file — do not edit; regenerated with the SDK. -->

# SigningCertificateApi — operations

Accessor: `client.signing_certificate_api` · Source: `amazon_iam/apis/signing_certificate_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.signing_certificate_api.delete_signing_certificate

- **Route**: `POST /?Action=DeleteSigningCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_signing_certificate(body: ActionDeleteSigningCertificateRequest | ActionDeleteSigningCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSigningCertificateErrorBody]`
- **Error**: `DeleteSigningCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteSigningCertificateRequest` | `amazon_iam/models/action_delete_signing_certificate_request.py` |
| `ActionDeleteSigningCertificateRequestDict` | `amazon_iam/models/action_delete_signing_certificate_request.py` |
| `DeleteSigningCertificateErrorBody` | `amazon_iam/errors/delete_signing_certificate_error.py` |

### client.signing_certificate_api.list_signing_certificates

- **Route**: `POST /?Action=ListSigningCertificates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_signing_certificates(body: ActionListSigningCertificatesRequest | ActionListSigningCertificatesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSigningCertificatesErrorBody]`
- **Error**: `ListSigningCertificatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListSigningCertificatesRequest` | `amazon_iam/models/action_list_signing_certificates_request.py` |
| `ActionListSigningCertificatesRequestDict` | `amazon_iam/models/action_list_signing_certificates_request.py` |
| `ListSigningCertificatesErrorBody` | `amazon_iam/errors/list_signing_certificates_error.py` |

### client.signing_certificate_api.update_signing_certificate

- **Route**: `POST /?Action=UpdateSigningCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_signing_certificate(body: ActionUpdateSigningCertificateRequest | ActionUpdateSigningCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateSigningCertificateErrorBody]`
- **Error**: `UpdateSigningCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateSigningCertificateRequest` | `amazon_iam/models/action_update_signing_certificate_request.py` |
| `ActionUpdateSigningCertificateRequestDict` | `amazon_iam/models/action_update_signing_certificate_request.py` |
| `UpdateSigningCertificateErrorBody` | `amazon_iam/errors/update_signing_certificate_error.py` |

