<!-- Generated file — do not edit; regenerated with the SDK. -->

# Logo — operations

Accessor: `client.logo` · Source: `act_on/apis/logo.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.logo.add_a_logo

- **Route**: `POST /api/1/logo`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_a_logo(*, body: Api1LogoRequest | Api1LogoRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Api1LogoResponse1`
- **Returns (raw)**: `ApiResult[Api1LogoResponse1, AddALogoErrorBody]`
- **Error**: `AddALogoErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Logo400Error1` [400] · `Api1Logo422Error1` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1LogoRequest` | `act_on/models/api1_logo_request.py` |
| `Api1LogoRequestDict` | `act_on/models/api1_logo_request.py` |
| `Api1LogoResponse1` | `act_on/models/api1_logo_response1.py` |
| `AddALogoErrorBody` | `act_on/errors/add_a_logo_error.py` |
| `Api1Logo400Error1` | `act_on/models/api1_logo400_error1.py` |
| `Api1Logo422Error1` | `act_on/models/api1_logo422_error1.py` |

### client.logo.delete_a_logo

- **Route**: `DELETE /api/1/logo/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_a_logo(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Api1LogoResponse4`
- **Returns (raw)**: `ApiResult[Api1LogoResponse4, DeleteALogoErrorBody]`
- **Error**: `DeleteALogoErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Logo404Error1` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1LogoResponse4` | `act_on/models/api1_logo_response4.py` |
| `DeleteALogoErrorBody` | `act_on/errors/delete_a_logo_error.py` |
| `Api1Logo404Error1` | `act_on/models/api1_logo404_error1.py` |

### client.logo.get_a_logo

- **Route**: `GET /api/1/logo/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_a_logo(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Api1LogoResponse2`
- **Returns (raw)**: `ApiResult[Api1LogoResponse2, GetALogoErrorBody]`
- **Error**: `GetALogoErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Logo404Error1` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1LogoResponse2` | `act_on/models/api1_logo_response2.py` |
| `GetALogoErrorBody` | `act_on/errors/get_a_logo_error.py` |
| `Api1Logo404Error1` | `act_on/models/api1_logo404_error1.py` |

### client.logo.get_logo_list

- **Route**: `GET /api/1/logo`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_logo_list(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Api1LogoResponse`
- **Returns (raw)**: `ApiResult[Api1LogoResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1LogoResponse` | `act_on/models/api1_logo_response.py` |

### client.logo.update_a_logo

- **Route**: `PUT /api/1/logo/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_a_logo(id_: str, *, body: Api1LogoRequest1 | Api1LogoRequest1Dict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Api1LogoResponse1`
- **Returns (raw)**: `ApiResult[Api1LogoResponse1, UpdateALogoErrorBody]`
- **Error**: `UpdateALogoErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Logo400Error1` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1LogoRequest1` | `act_on/models/api1_logo_request1.py` |
| `Api1LogoRequest1Dict` | `act_on/models/api1_logo_request1.py` |
| `Api1LogoResponse1` | `act_on/models/api1_logo_response1.py` |
| `UpdateALogoErrorBody` | `act_on/errors/update_a_logo_error.py` |
| `Api1Logo400Error1` | `act_on/models/api1_logo400_error1.py` |

