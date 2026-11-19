# Recon AI interview guide

## How would you introduce the project in 30 seconds?

“We built Recon AI to help finance teams decide whether the evidence supports an invoice. A purchase order tells us what was ordered, a goods receipt tells us what arrived, and an invoice tells us what the supplier billed. We read PDFs and spreadsheets, use Gemini to extract fields and match unfamiliar descriptions, then run checks on quantities, prices, currency and other evidence. The reviewer gets a verdict, the reasons behind it, and a report they can trace back to the documents. For imports, we also reconcile customs and commercial invoice evidence.”

## How would you walk through the architecture in two minutes?

“There are three application services. The Next.js frontend is where a reviewer uploads files, starts a reconciliation, inspects discrepancies and downloads a report. It also acts as a backend for the frontend. The browser calls the same origin, and the Next.js server forwards API requests upstream. In the Azure setup that can go through Azure API Management. The gateway subscription key stays on the server.

“The second service is a FastAPI application. It checks the caller’s identity and access, validates the request, records the files and run in PostgreSQL, and enqueues work. The third service is a Python worker using Procrastinate, which also uses PostgreSQL. The API can return the run identifier while extraction and reconciliation continue. The worker opens its own database sessions and resolves the files from storage. Locally that can be the filesystem. In Azure we have a file-share backend, so the API and worker can run in different pods.

“Take a domestic invoice. The worker parses the PO and goods receipt spreadsheets, sends the invoice PDF to Gemini, and asks Gemini to match invoice lines to PO lines. Python then checks the invoice math, matched prices and quantities, and sums receipts for the matched PO position. If ten units were invoiced and only eight were received, the reviewer sees that discrepancy even if the model is confident it found the right part. The worker writes an Excel report and updates the run. The frontend polls the API and offers the report when it is available. The generic platform can also run checks defined by an analyst, and the import workflow adds an evidence chain through the Bill of Entry, commercial invoice and tax invoice.”

### How should an interview assistant use this file?

Answer the specific question in two to four speakable sentences first. Use “we” for team or system behavior and expand with a walkthrough, an identifier or a worked example when asked. Specify the workflow when naming a model, OCR provider, verdict or endpoint. Section source notes are repository-relative pointers for follow-up. All facts needed for an answer are in the text. Worked numbers and identifiers are illustrative. Personal contributions, production measurements and Air India’s cluster configuration require information from the candidate or platform team. An appropriate answer is “I can explain the implementation. I’d need our deployment data to give you that number.”

### Where should I look for a particular question?

| Interview question | Section |
|---|---|
| What happens after I click Run? What does each server own? | [1. Request journey](#section-1) |
| Who uses the dashboard? How do users sign in, see evidence and poll? | [2. Frontend and identity](#section-2) |
| Does every invoice go through OCR? How do we read messy tables? | [3. Ingestion and OCR](#section-3) |
| Which model, prompt and library does each workflow use? Can Gemini approve payment? | [4. Models and prompts](#section-4) |
| How are generic checks defined, tested and executed? | [5. Generic reconciliation](#section-5) |
| How do PO matching, repair orders and short receipts work? | [6. Domestic reconciliation](#section-6) |
| How do customs documents and incomplete evidence change the answer? | [7. International reconciliation](#section-7) |
| What is in PostgreSQL, what is in Azure Files, and how does retry work? | [8. Persistence and jobs](#section-8) |
| How is the frontend packaged for AKS? Which identity reads which secret? | [9. Azure deployment](#section-9) |
| How do we organize, test and troubleshoot the code? How would we measure quality? | [10. Engineering and operations](#section-10) |
| Which HTTP methods and paths exist, who can call them, and what do they return? | [11. API inventory](#section-11) |
| How do we evaluate Gemini extraction, score line items and decide whether a prompt change passes? | [12. Domestic invoice extraction evals](#section-12) |

The application walkthrough reflects revision `64b2fef` on `main-develop-mk`. The domestic extraction eval was added in `e6b42ab` on `implement_evals`. A configuration override, database-backed processor, or a different deployment revision can change effective behavior.

<a id="section-1"></a>

## 1. What happens after I click Run?

**Spoken answer.** “A file upload gives us a reusable file ID. A run request tells us what those files mean for this workflow. The API validates their roles, creates an organization-scoped run, and queues a job. The browser gets an ID it can poll. The worker reads durable inputs, executes the checks and publishes results that the API can serve later.”

```text
Browser → Next.js same-origin /api proxy → optional APIM → FastAPI
                                                         ├─ file bytes → StorageService
                                                         ├─ file/run rows → PostgreSQL
                                                         └─ deferred job → Procrastinate in PostgreSQL
Python worker ← queued callable and run ID
    ├─ read rows and resolve source file keys
    ├─ parse sheets / OCR pages / call Gemini as the workflow requires
    ├─ reconcile, persist checks, save result artifacts
    └─ update application run state
Browser → poll run detail via Next.js → request report via authorized download route
```

**A concrete domestic request sequence**

1. The browser posts multipart files to `POST /api/files/upload`. The API validates the allowed type and size, computes a SHA-256 fingerprint, and can return an existing file for that organization. File metadata includes a public identifier and storage location. The client keeps the returned IDs.
2. The browser posts JSON to `POST /api/pogrn-runs`. The body has a `documents` array of `{document_type, file_id}` objects and can include `run_name`, `workflow_type` and `config`. For a normal domestic run, it needs invoice input, exactly one reference and exactly one proof. The API resolves the files in the caller’s context, records the run and associations, and stores the job identifier. A successful create returns HTTP 201 with a run object.
3. The worker is already listening on its configured queue. It uses the run ID to open a new database session, locate files, expand any supported invoice archive, and process the inputs. The HTTP request is finished by this point. Closing the browser does not end the job.
4. The domestic frontend checks active runs at five-second intervals on its list/detail views. A completed run can contain rejected invoices. Run status answers “did processing finish?” and invoice verdict answers “did the evidence support this invoice?”
5. The completed row carries counts, invoice results, model usage, filename and a relative report key. The browser requests `GET /api/pogrn-runs/{run_id}/download`. FastAPI resolves the organization’s run and reads its artifact through storage.

**Why split the services?** The frontend needs a browser-facing session and a server-only gateway credential. The API needs predictable request handling and control over who can start work. A worker may spend minutes waiting on an OCR service, throttling model calls or generating a workbook. Separating those lifetimes lets the reviewer leave and return to a persisted result. It also introduces a failure boundary between creating a run, enqueueing work, saving output, and publishing the completed status.

**Is PostgreSQL a fourth server?** It is a shared infrastructure dependency. The three application workloads are frontend, API and worker. Compose also starts a PostgreSQL container and a one-shot Python dependency installer. A worker has an HTTP health listener, while business commands reach it through the queue.

Repository references include `docker-compose.yml`, `packages/api/src/api/routes/files.py`, `packages/pogrn/src/pogrn/api/router.py`, `packages/pogrn/src/pogrn/runtime/run_execution.py`, `frontend/components/pogrn-runs/pogrn-run-page.tsx`.

<a id="section-2"></a>

## 2. What does the frontend do, and how does authentication work?

**Spoken answer.** “The frontend translates business actions into API calls and makes the evidence readable. It uses Next.js App Router and React, with a server-side proxy for upstream traffic. The API validates the user independently of which buttons or pages the frontend shows.”

### Which screens exist and who can actually reach them?

| Area | What the screen or route is for |
|---|---|
| Entry points | `/`, `/login`, `/superadminlogin`, `/unauthorized`, `/dashboard`. A separate `/document-compare` page also exists. |
| Domestic, repair and import runs | `/dashboard/pogrn-runs`, `/dashboard/repair-orders`, `/dashboard/pogrn-international-runs`, each with run and document detail views. The route policy lists organization admins and users. Repair orders use the domestic API with a workflow discriminator. |
| Document stores | `/dashboard/document-store` and its detail page present document types, extraction results, schemas and previews. `/dashboard/recon-document-store` covers prepared run inputs. |
| Generic configuration and execution | Process list/detail and check builder, run list/detail, batch detail, and processor list/detail have App Router pages. A process is a reusable definition. A run records an execution. |
| Administration and reports | Organization list/detail and processor pages are assigned to super admins in the frontend. Both admin roles can open user management. The Reports landing page is a placeholder. Usable POGRN downloads are on run screens. |

The frontend permission table currently assigns **empty role lists** to document store, generic reconciliation processes, reconciliation runs, batch runs and recon document store. Its matching rule uses `allowedRoles.includes(role)`. These pages have code and the backend routes have their own authorizations. A claim that every dashboard feature is enabled for every authenticated reviewer would misdescribe this checkout. For example, the processor API permits certain organization-admin operations even though the frontend processor page is restricted to super admins.

### How does an API call travel from React to FastAPI?

Domain clients use a small **native fetch** wrapper with an Axios-like response shape. It handles JSON, text and binary downloads, error status and request ID. TypeScript converters map fields such as `run_name` to `runName`. Interactive components use `'use client'`. Radix components, Tailwind, React Hook Form and Zod support the UI. PDF.js renders pages. For OCR-backed fields, page coordinates support an overlay. A table cell can instead be traced by worksheet and row/column.

The Next.js catch-all handler at `/api/[...path]` receives same-origin requests. It applies a per-path HTTP method policy and uses a server-side upstream base URL. It builds a limited set of request headers, attaches the subscription credential when configured, and can turn the token cookie into a bearer header. It streams the request body and upstream response, preserves redirects for the client, and carries a request ID through errors. A proxy configuration error, an unreachable upstream, a rejected identity and a business validation error warrant different diagnoses.

**Which routes does Next.js serve itself?** App Router pages, static assets, runtime configuration, and its own `GET /health` are frontend responses. The catch-all exports GET, POST, PUT, PATCH, DELETE, HEAD and OPTIONS. The path policy decides which are allowed. The handler forwards supported business operations upstream. The backend also has `/health` on its own service, plus `/ready`. FastAPI's interactive API docs belong to the backend.

### What is the difference between a user login, an APIM key and a pod identity?

- **User session.** The API supports password, Microsoft Entra SAML and hybrid modes. Compose selects password by default. SAML is configurable across environments. Ordinary password login honors the auth mode. There is a dedicated active-super-admin password login route. Password login returns an app JWT and public user information. When enabled, the login attempt policy tracks failed attempts and temporarily locks out repeated failures.
- **Entra sign-in.** Recon AI acts as a SAML service provider. The login route creates a request, records the request ID and sets a correlation cookie before redirecting to Entra. The assertion consumer receives `SAMLResponse` and `RelayState`, validates the response and correlation, checks replay state and resolves the application user. It issues a Recon AI session token in an HttpOnly cookie. The frontend can hydrate public user metadata from `/api/auth/session`. Logout and SAML single logout clear the app cookies. The password client has a different token handling path.
- **Authorization.** FastAPI decodes the app JWT, looks up the user, verifies active status, then applies the route's dependency and resource scope. Some routes explicitly require `org_admin`, even for a caller with platform administration privileges. User administration also checks whom the caller is managing. The endpoint inventory specifies these boundaries.
- **Server credentials.** A subscription key identifies the frontend’s access to the upstream API gateway. An Azure workload identity obtains tokens for cloud resource access. Neither one establishes the reviewer's organization or gives the reviewer permission to change someone else’s run.

Repository references include `frontend/app`, `frontend/lib/api-client.ts`, `frontend/lib/route-permissions.ts`, `frontend/lib/server/upstream-api.ts`, `frontend/app/api/[...path]/route.ts`, `packages/api/src/api/dependencies.py`, `packages/api/src/api/routes/saml_auth.py`.

<a id="section-3"></a>

## 3. Does every invoice go through OCR?

**Spoken answer.** “We choose the extraction path by input and workflow. Generic scanned documents can use OCR before a language model sees their text. Domestic invoice PDFs go directly to Gemini. Import clearing-house bundles use OCR to identify pages and recover several document types, while standalone import tax invoices use the PDF input path. A spreadsheet already has rows and cells, so we read those directly.”

| Input and workflow | What the worker reads | What consumers receive |
|---|---|---|
| Generic scanned PDF or image, OCR-enabled processor | Provider-specific OCR result. The workflow can generate text or HTML that retains layout | Text, pages and geometric evidence for extraction and viewing. Batch output can be split into shards. |
| Generic Excel/CSV/TSV and domestic/import PO and receipt sheets | Workbook cells or delimited rows. The sheet reader handles merged regions, dates and spreadsheet coordinates. Detector/extractors locate headers and flat tables. XLSX uses openpyxl and legacy XLS reading uses xlrd. | Typed or normalized rows, inferred or mapped fields, and source spans where produced. Domain adapters group order and receipt rows by their identifiers. |
| Domestic supplier invoice | PDF bytes and a text prompt with expected invoice shape, through the shared Gemini client | Invoice and PO references, vendor, currency, totals, tax and line items for matching and arithmetic. A PDF input path need not produce OCR coordinates. |
| International clearing-house bundle | OCR/layout, then Gemini over summary and classified page ranges | BoE summary references, Part II entries, commercial invoice blocks, embedded tax blocks, source names and page ranges. |
| International standalone tax PDF | The current live standalone function treats one whole PDF as one tax invoice across its pages. It checks file size/page count and caches the output | One logical extraction block with page bounds, normalized lines and a merge report when generated. Multiple uploaded PDFs can yield multiple invoices. |

### How do Azure Document Intelligence and Google Document AI fit?

`resolve_ocr_runtime_config` chooses an explicit provider argument first, then `OCR_PROVIDER`, then the code default (Azure). It loads provider-specific options from configuration. Local Compose explicitly sets Google. This accounts for both answers an interviewer might hear about “the default.” Check the effective settings used by the worker for a specific run.

**Azure.** The OCR integration uses `azure-ai-formrecognizer` and its `DocumentAnalysisClient`. The configured model default is `prebuilt-read`. The runtime resolves the service endpoint from Key Vault, builds an Entra credential, checks service access and uses the analysis poller. Output includes page text and geometry that the adapter can turn into the platform layout. A vault access failure and a Document Intelligence authorization failure occur at different stages. Azure OCR does not require the user to supply a service API key.

**Google.** The adapter uses Google Cloud Document AI with a configured project, location and processor. Google's client obtains application credentials. The project/processor IDs identify the OCR resource. A direct synchronous request can process a suitable input. The batch path stages data in Cloud Storage, submits a long-running processing request and reads output shards. Page limits, options such as native PDF parsing, and the caller influence routing. These credentials serve a different purpose from the `GOOGLE_API_KEY` used for direct Gemini calls.

### Why retain layout, and what if OCR is wrong?

Consider two columns labelled “ordered” and “received”. Flattening a page into words can preserve both numbers while losing the association that matters. Text layout or HTML helps preserve column and row context for the extractor. `bboxsearch` can match an extracted value to tokens or blocks, aggregate boxes per item and page, and supply evidence for a PDF overlay. Repeated totals, missing text and poor scans can make a field ambiguous. The reviewer can use the source page. A model-generated number on its own supplies no geometric evidence.

The generic OCR job works in an artifact workspace and can reuse cached output keyed by information including organization, storage location, file hash and provider. It verifies that the expected files exist. Structured files can skip OCR. A retry can request reuse of prior results. If extraction fails, inspect the source, provider result, layout and extracted object in that order. This locates whether the failure arose in recognition, interpretation or a subsequent comparison.

Repository references include `packages/contextract/src/contextract/config.py`, `packages/contextract/src/contextract/providers`, `packages/jobqueue/src/jobqueue/jobs/ocr_processing.py`, `packages/filextract/src/filextract/excel`, `packages/bboxsearch/README.md`, `packages/pogrn_international/src/pogrn_international/ingestion/claim_processing.py`.

<a id="section-4"></a>

## 4. Which LLMs do we use, and what exactly do we ask them to do?

**Spoken answer.** “Both purchase-order workflows pin Gemini 3.1 Flash-Lite. The generic platform selects a model by processor and call type. Its defaults include a Flash model for schema inference and a Flash-Lite model for data extraction. We use models to interpret documents, propose matches and suggest checks. The checks that decide whether a matched receipt covers the invoice quantity are ordinary Python.”

| Workflow or call | Model and client | Inputs → output → consumer |
|---|---|---|
| Generic schema inference | The processor can override the `schema_extraction` system default of Google `gemini-flash-latest`, via LangChain's Google wrapper. The extractor factory also has a separate fallback path. | Layout and extraction instructions → schema/field descriptions → document artifact and downstream population or process designer. |
| Generic extraction and contract rules | Per-prompt provider/model. The `data_extraction` default is `gemini-flash-lite-latest`. Custom-schema data extraction, custom single-document extraction and reconciliation-schema defaults use `gemini-flash-latest`. Structure/rule stages load their named prompt config. | Source text/layout plus schema, prompt and optional instructions → parsed object, contract rules or reconciliation schema depending on the step → run checks, compiled rules, or evidence viewer. |
| AI suggestions for the process builder | The API calls `GetAISuggestedChecks` with two schemas and no explicit model override. It resolves `check_suggestions` to Google `gemini-flash-latest` and uses `ChatGoogleGenerativeAI`. | Schema labels, field paths and optional instructions → parsed and validated suggestions with operators, paths, confidence and reasoning → editable check definitions in the builder. |
| Domestic invoice extraction and matching | Fixed `gemini-3.1-flash-lite` via `google-genai`. Run config ignores an incoming `gemini_model` override. | PDF + invoice schema/prompt → invoice JSON. Extracted invoice + candidate PO rows → proposed line matches, self-validation fields, confidence and reasoning → deterministic checks and classifier. |
| International clearing, tax and cross-document work | Same pinned model and shared `google-genai` client. Calls can send text or PDF bytes depending on the step. | OCR text, page slices, tax PDF, candidates or line arrays → classifications, extracted blocks, proposed matches and vendor comparisons → linking, clearing validation, tax-vs-PO/GRN checks, and BoE rollup. |

### How is the generic model resolved? Why are there other names in the repo?

A processor can store a prompt entry as a path or as an object containing `prompt` and `llm_config`. The call name selects the entry. When enabled, the loader merges call-specific defaults with explicit settings for model, provider, temperature, timeout, retries and output budget. A missing required prompt can stop the stage. The schema-extraction job also has a factory fallback if it cannot load that config. The independent factory defaults to `gemini-2.5-pro` for Google, `gpt-4o` for OpenAI and `claude-3-5-sonnet-20241022` for Anthropic. Earlier seed migrations contain other model IDs. A `latest` alias is the configured string, not a recorded version of the provider's weights. To answer “which model ran yesterday?”, inspect that run's configuration and recorded diagnostics.

The generic factory can instantiate LangChain adapters for Google, OpenAI and Anthropic. There are environment key names and defaults for these providers. That establishes capability. The POGRN call sites explicitly use Gemini. The check-suggestion HTTP route uses its system default even though the Python helper permits an override. An exact answer names the call site before the provider.

### How do we change a prompt and know whether it helped?

For domestic invoice extraction we can run the existing prompt and the candidate prompt against the same labeled PDFs, write each run to its own output directory, and inspect which fields improved or regressed. The CLI scores one run at a time. [How the domestic extraction eval works](#section-12)

For the generic platform, an administrator can change a processor’s named prompt, inspect default/custom content, update its call settings or reset a customization. The prompt service stores custom content and updates the processor’s prompt mapping. A document can also carry instructions keyed by workflow step. For domestic and international POGRN, the extraction schema and task-specific Markdown prompts live with the domain code. A change to output shape has to agree with normalization, the checks and the report.

One testing detail matters for imports. The international extraction cache is tied to the file and pipeline, and its cache-key function deliberately ignores prompt, model and schema changes. A cached rerun may return the previous extraction after a prompt edit. To evaluate that edit, use fresh or explicitly cleared test inputs, hold the documents and controls constant, and compare the extracted fields and final verdicts. Repository references include `packages/api/src/api/services/prompts.py`, `packages/pogrn_international/src/pogrn_international/ingestion/extraction_cache.py`.

### Where do credentials, retries and data validation enter a Gemini call?

For POGRN, a Google API key selects the direct Google client. Without a direct key, the shared runtime resolves its configured Apigee collection and obtains the gateway credential from Azure Key Vault. It creates a Google Gen AI client in Vertex mode with a custom base URL and `api-key` header. The model stays the same. APIM handles frontend-to-API traffic. Apigee handles worker-to-model traffic. Azure Document Intelligence is a separate OCR service.

For a PDF call the client constructs a PDF MIME part and a text part and supplies a system instruction. JSON helpers parse model text into an object, check required top-level keys when requested and retry malformed output within a bound. For example, reconciliation requests `line_items`. Parsing validates structure. A plausible price can still be wrong. Python checks, source references and review outcomes address that second problem. Describe the actual prompt-and-parse path before suggesting provider-native structured output as a possible enhancement.

The shared client tracks calls and usage by step, throttles requests against a per-client RPM budget, sets SDK HTTP retry options and handles eligible transient failures with bounded retries and jitter. JSON parse retries can incur additional calls. A configuration failure, rejected credential or persistent bad response needs investigation. Retries alone cannot fix it. Token usage can explain cost drivers, but an invoice-level cost requires actual usage, model pricing and gateway terms.

### Are we training a model, using RAG, or running an agent?

The documented runtime supplies prompts, evidence and schemas to existing models. For PO matching the application selects PO rows and includes them as context. The worker controls the workflow and selects which function to invoke. The visible evidence lookup searches OCR coordinates. These paths support a description of prompted extraction and matching. They do not establish a training pipeline, vector database or autonomous payment agent.

Repository references include `packages/llmhelpers/src/llmhelpers/llm_config.py`, `packages/llmhelpers/src/llmhelpers/check_suggester.py`, `packages/llmextract/src/llmextract/factory.py`, `packages/llmextract/src/llmextract/pogrn`, `packages/jobqueue/src/jobqueue/jobs/llm_utils.py`, `packages/api/src/api/routes/reconciliation_processes.py`.

<a id="section-5"></a>

## 5. How do you turn a document into a reusable reconciliation process?

**Spoken answer.** “A processor tells us how to read a document. A reconciliation process tells us which documents and fields to compare. A run applies that definition to particular inputs and records the results. Those are separate objects, so analysts can change a check or run a new batch without rewriting the extraction service.”

### Worked example A — a generic invoice and service confirmation

Suppose an invoice says service `S-17` cost 500 and a confirmation sheet records service `S-17` with an authorized amount of 480. These are synthetic values.

1. Upload the invoice file. Then post form fields to `/api/documents/upload` with the returned `file_id`, a name, `document_type=claim`, a processor ID and any processor instructions. The file is the byte content. The document is a processing instance with a role and configuration. A proof document can be created for the confirmation sheet.
2. A processor’s workflow definition identifies its starting step, callable jobs and success/failure transitions. For an OCR-enabled invoice processor, the worker validates the file, obtains or reuses OCR/layout, runs its extraction steps and persists status and artifacts. A structured sheet follows its tabular path. A document can now expose its schema and extracted values. Completing extraction alone says nothing about whether 500 is permissible.
3. In a process definition, associate the claim and proof, designate the service identifier as a matching key, and add an amount comparison. Optional reference documents supply rules, for example a contract rate card. Publishing validates document associations, the required schemas and check configuration. A dry run lets an analyst see the effect of a check definition before relying on it.
4. An authorized organization admin creates a generic reconciliation run. The run workflow handles document preparation/extraction for the roles present, invokes the reconciliation engine and persists results. Matching identifies the service instance first. The amount check then compares its extracted values. For exact equality, 500 and 480 fail. A mismatch on a different service would be the wrong comparison.
5. The operator can inspect the run, per-check outcome, extracted data, source file or OCR/layout evidence, and log where available. Generic output is a structured run/check result. The specialized domestic Excel report belongs to the POGRN workflow.

### Which checks are configurable, and what does the engine execute?

- **Field validation** tests one field under a configured operator. **Field comparison** resolves paths from the relevant document roles and compares the values. Fields may be nested or inside repeating line arrays. The one-to-one pairing path uses matching keys to select an unused candidate before running comparison checks.
- **Computed fields** describe derived values, such as a quantity multiplied by a rate. The expression model and supported operators allow a derived field to participate in checks. There are endpoints to define, edit and validate expressions. A computed value still depends on the quality and units of its inputs.
- **Rule-based comparison** applies compiled contract rules. A contract workflow can extract a rule description in JSON. `rulecompiler` maps recognized patterns such as a fixed rate, tiered charge, percentage or lookup table to executable Python and a schema manifest. The process publish flow can copy compiled rules from the reference document. The engine can then evaluate the mapped rule for an instance.
- **LLM-labelled checks** exist in the API model, validation and suggestion UI. The executor in this revision dispatches field comparison, field validation and rule-based comparison, with an unsupported-type error for other types. Do not promise live semantic-check execution solely because a check definition can carry an `llm_prompt`.
- **Batch reconciliation** separates preparing documents from pairing them. A batch can use files or prepared documents from the recon store. Matching-key checks link claim to proof and, where applicable, reference to claim. The API offers a candidate-run preview, batch log and individual document artifacts. Ambiguous, absent or badly chosen keys can give unusable pairings. Inspect these before interpreting an amount discrepancy.

**How do we distinguish a matching failure from a check failure?** Generic result models record matching status (`matched`, `not_found`, `error`), individual check status (`passed`, `failed`, `error`, `skipped`) and reconciliation status (`reconciled`, `not_reconciled`, `partially_reconciled`, `error`). The persisted check can include actual and expected values, execution time, error details and array-item results. In the service-confirmation example the matching key succeeds and the amount check fails. An absent confirmation for that service is a different finding. See `packages/reconengine/src/reconengine/models.py`.

**What is a practical limit?** The generic engine has specific branches for zero, one or two repeating document roles in a check group. Three or more instance roles together are unsupported in that execution path. The specialized import workflow explicitly implements its multi-document relationships and policies.

Repository references include `packages/api/src/api/routes/documents.py`, `packages/api/src/api/services/reconciliation_validation.py`, `packages/jobqueue/src/jobqueue/workflows`, `packages/jobqueue/src/jobqueue/batch_run_matching.py`, `packages/reconengine/src/reconengine/executor.py`, `packages/rulecompiler/src/rulecompiler/patterns`.

<a id="section-6"></a>

## 6. How does domestic three-way matching work?

**Spoken answer.** “We ask three questions about each invoice. Is it internally consistent? Do its lines agree with what we ordered? Do the receipts actually cover the billed quantities? Gemini helps when supplier descriptions differ from the PO wording. The matched position then gives us a concrete place to check the price, quantity and receipts in code.”

### Worked example B — a correct invoice price and a short receipt

Assume invoice `INV-A` bills ten units at INR 100 each. The matching PO position orders ten at INR 100. Two GRN entries for that same position record five and three units. Assume the entity, vendor, currency, tax and invoice math all pass. The numbers are illustrative.

| Stage | Evidence and decision |
|---|---|
| Inputs | One PO reference sheet, one GRN proof sheet, and at least one invoice input. The worker can expand supported invoice ZIPs into member PDFs. It parses reference rows once and processes invoices with a bounded thread pool. |
| Invoice extraction | Gemini reads the PDF and produces the invoice number, PO reference, vendor and lines. Normalization prepares values for downstream code. A missing identifier merits investigation before matching. |
| Layer 1 — self-validation | Gemini's reconciliation response has self-validation fields. Python recomputes the configured entity and currency tests and invoice arithmetic from extracted data. Ten times 100 agrees with the illustrative pre-tax amount of 1,000. |
| Layer 2 — PO | The service passes the invoice and candidate lines for its PO to Gemini. The resulting match includes the PO position and confidence. The deterministic path verifies price, ordered quantity and PO currency against that match. In this example all agree. |
| Layer 3 — GRN | Code takes the PO’s receipt rows, groups by position and sums the received quantities. Five plus three gives eight. Eight is less than ten, so the receipt check fails and the reason includes both quantities. A high match confidence cannot supply the missing two units. |
| Rollup and report | With the other controls passing, the default raw verdict is `Reject`. The workbook maps that to `Hold - Review Required` and puts it on the Review Required sheet. Detail retains line evidence. A completed run can therefore record a reviewable exception. |

**How much variance do we allow?** The domestic config defaults include INR, absolute unit-price tolerance 1.0, math tolerance 0.99, and minimum match confidence 85. They address different comparisons. The GRN test is received quantity ≥ invoiced quantity. A confidence score is an input to match acceptance. It is not a measured probability of a correct payment. Inspect the effective run config before quoting a threshold for a real case.

**What happens when the evidence is missing?** The classifier handles a system error separately, then combines the three layer results. With sufficient evidence all passing it returns `Ready to Pay`. A failing self-check can take precedence over a later missing-data condition. Missing reference or proof rows can yield specific data-gap messages. A known order position with an actual quantity shortfall, as in the example, is a concrete failed control. The workbook groups business exceptions, data gaps and system errors for different follow-up actions.

**What actually reaches the reviewer?** The standard five sheets are Summary, Verified, Review Required, Data Gaps & Errors, and Detail. `Ready to Pay` maps to Verified. The raw verdict, mapped label, layer summaries, reasons and receipt details answer different questions. Persisting source filenames and reasons lets the reviewer raise a specific issue such as “two units have no receipt evidence.” Payment execution or ERP posting is outside this workflow.

**Where do repair orders fit?** The domestic API accepts `workflow_type=repair_orders` and defaults to `domestic_pogrn` when omitted. Repair orders have their own UI pages, extraction instructions and report columns/labels. The reference is an RO list, the proof is a GRN list, and the jobs reuse the domestic engine. Older untyped runs resolve to domestic.

Repository references include `packages/pogrn/src/pogrn/domain/config.py`, `packages/pogrn/src/pogrn/ingestion`, `packages/pogrn/src/pogrn/reconciliation`, `packages/pogrn/src/pogrn/reporting`, `packages/pogrn/tests/test_price_qty_checks.py`, `packages/pogrn/tests/test_workflow_variant.py`.

<a id="section-7"></a>

## 7. Why does international reconciliation need a separate workflow?

**Spoken answer.** “On an import we also have to show that the supplier and customs evidence describe the same shipment. A clearing-house PDF can contain several invoices. We identify each Bill of Entry line and commercial invoice, link the tax evidence, then check it against the order and receipts. A correctly priced tax invoice can still lack the customs evidence needed for approval.”

**What are those documents?** The PO records the order. The GRN records receipts. A commercial invoice describes the supplier’s billed items and values. A Bill of Entry (BoE) is customs evidence. The summary lists invoice references and Part II supplies invoice-level detail. A clearing-house PDF is the bundle holding these related sections. Tax invoices may appear within a bundle or arrive separately. A single PDF, a logical invoice, a BoE entry and an invoice line are different units of work.

**What does the API accept?** One PO, one GRN and at least one clearing-house PDF or supported ZIP. Standalone tax PDFs/ZIPs are optional at run creation. The business policy describes tax evidence required for approval. Accepting an input set is an opportunity to report missing evidence. It does not pre-approve the invoices.

**How does the worker order the evidence?**

1. Resolve files in a temporary workspace, safely expand PDF archives, check input readability and initialize required providers. Parse the PO and receipt sheets. Preserve the source name and identity of each input/member.
2. For each clearing PDF, recover OCR/layout and read the BoE summary invoice numbers. Classify page sections and extract separate Part II, commercial and embedded tax blocks. Each block carries source and page bounds. The standalone tax extractor reads the whole PDF and can merge duplicate line items with a retained merge report.
3. Wait for the extraction phase to account for all scheduled inputs, including errors. This **extraction barrier** matters because a commercial reference that appears unmatched while another file is still processing may acquire a match later. An extraction error stays visible.
4. Clearing Step 1 compares BoE Part II to commercial evidence for the relevant invoice numbers within the clearing PDF. It examines item correspondence, quantities, prices, amounts, vendor and unused lines. The policy requires the complete clearing file to pass. Persist per-invoice assessments to explain the result.
5. Link eligible standalone tax evidence to clearing/commercial evidence and combine linked blocks as appropriate. Use the domestic-style self/PO/GRN controls for eligible tax inputs, with international configuration and verdict handling. Compare tax lines with commercial and BoE evidence and roll up by BoE entry. Ambiguous linkage or a failed mandatory check blocks automatic approval.
6. Persist extraction records, reportable line and file assessments, the full JSON result, a workbook and run summaries. The detail API supplies clearing-validation views, selected artifacts and line-item merge groups.

### Worked example C — the bundle has two customs entries and only one tax match

Assume one clearing PDF lists entries `COM-A` and `COM-B`. Each has a Part II block and commercial evidence. Step 1 passes. Only one tax invoice arrives, and its commercial reference uniquely links it to `COM-A`. Assume its price, PO, GRN and other controls pass. Identifiers are illustrative.

The worker completes extraction before matching. The matched entry can proceed through its tax comparisons. The BoE workflow counts two entries and one without a tax invoice. The missing entry produces a line with `overall=STOPPED` and failed comparison fields because required evidence is absent. The implementation test for this case keeps the successful line for the matched entry and the stopped line for the other. A reviewer can look at the tax-invoice missing-data category and the source/entry reference to request the missing document. It would be inaccurate to report that the entire bundle was payable because Step 1 passed, or to invent a tax invoice number for the missing entry.

**How are the verdicts named?** International policy uses `PASS`, `REVIEW` and `FAIL` for final business disposition. An internal line can be `STOPPED` or a comparison can be skipped. A reused tax-vs-PO/GRN subresult can say `Ready to Pay`. Quote the level of the result before quoting its label. A subresult cannot independently approve an import payment.

**What differs in the thresholds and report?** International defaults include USD, minimum match confidence 80, Step 1 match confidence 70, vendor confidence 80 and separate absolute/relative line-price tolerances (0.02 and 0.005). The workbook has clearing-house sections for reconciled invoices, missing tax or PO/GRN evidence, mismatches, document-pair comparisons and self-validation. The JSON carries more evidence for programmatic inspection. Policy also describes the information a manual exception should record, including reviewer, source, justification and decision time. That requirement alone does not establish an implemented approval or override API.

Repository references include `packages/pogrn_international/POLICY.md`, `packages/pogrn_international/src/pogrn_international/runtime/worker.py`, `packages/pogrn_international/src/pogrn_international/reconciliation`, `packages/pogrn_international/src/pogrn_international/reporting`, `packages/pogrn_international/tests/test_boe_workflow.py`.

<a id="section-8"></a>

## 8. What lives in PostgreSQL, what lives in storage, and how do jobs recover?

**Spoken answer.** “PostgreSQL is both our relational system of record and the backing store for the task queue. The file backend holds original uploads and generated artifacts. A public run ID gets us to a database row. That row supplies the storage key and the evidence needed to serve the right organization’s result.”

| Entity family | Relationships and useful fields |
|---|---|
| Organizations and users | Users have a role, active state and organization association where applicable. Login-attempt and SAML replay records support authentication controls across requests. |
| Files, documents, processors | A file identifies stored bytes, fingerprint and storage location. A document references a file and a processor, has a business role, instructions, processing status and extracted schema or metadata. A processor describes how to read the document, including workflow and prompt configuration. |
| Generic processes and checks | A process links process-document rows and checks. Definitions can be drafted and published. Check definitions describe paths, operators, roles, matching keys or rules. |
| Generic runs and batches | A reconciliation run links run documents and per-check results. A batch groups batch documents and creation of constituent runs. Recon-store documents support reuse of prepared inputs. |
| Domestic POGRN | `pogrn_runs` has the public ID, org, config, workflow variant, state, job ID, invoice results and output metadata. `pogrn_run_documents` connects input files to roles. |
| International POGRN | `pogrn_international_runs` and its document rows identify the run and inputs. `pogrn_international_run_extractions` records logical extractions for drill-down. Source/page, extraction data, summary and result keys support investigation across documents. |
| Queue | Procrastinate's own database objects hold deferred tasks and execution state. Application rows retain business status, messages and results. A successful queue invocation and a business pass have different meanings. |

### How does a file travel between two pods?

For a PO upload, the API validates the bytes, records a file row and uses the storage service. Reuse is scoped by organization and file identity. Run-document deduplication is configurable. A reused file row can be repaired from the current upload if its stored bytes are missing. The worker gets the logical storage type and key from metadata, then resolves a path in its own context. For local files that can be a filesystem path. The Azure backend can materialize a remote file or directory into a temporary cache for libraries that require a path. The final workbook is explicitly saved via the `results` backend. Merely writing a workbook into the worker’s temporary directory would not publish it.

The Azure Files backend uses one configured share with logical prefixes `data/uploads`, `data/run_documents` and `results`. A domestic key has the form `pogrn_runs/{run_public_id}/{filename}`. International outputs use `pogrn_international_runs/{run_public_id}/{filename}`. Stored relative keys allow the same download logic in both environments. PostgreSQL also contains structured result data and metadata. Saying “everything is in files” would lose the reason run queries and filters work.

### How do you manage database sessions and migrations?

The DAL builds a SQLAlchemy engine and session factory, uses psycopg for PostgreSQL, enables pool pre-ping, and has PostgreSQL pool sizing controls. FastAPI’s `get_db()` yields a request session and closes it. Worker code uses `with get_db_session()`, which commits successful work, rolls back exceptions and closes the session. Repository methods own persistence operations. Long model calls and concurrent invoices should use short, independent database scopes. A SQLAlchemy session represents mutable transaction state.

Alembic revisions evolve the schema. Revision IDs must be globally unique and point at the intended parent. The migration graph should have the intended head. The API initializes the database and runs Alembic to head when configured. This snapshot sets `RUN_DB_MIGRATIONS = True`. Revision 038 installs the Procrastinate schema on PostgreSQL. The worker explicitly initializes with migrations disabled to avoid competing on DDL. The database also needs the Procrastinate schema for the queue to function. Creating a table for runs alone cannot make a worker start receiving jobs.

### What does the queue actually execute? What if a worker dies?

The queue adapter defers a registered generic Procrastinate task with a dotted Python callable, arguments and job metadata. The worker imports the callable and invokes it. For POGRN the target identifies either the domestic or import orchestration function and receives the run ID. The worker listens on the configured document queue. Generic processors can chain smaller jobs using step results and the next workflow transition. Queue configuration and DB access must agree across the API and worker.

A POGRN failure callback can mark a run failed. Status synchronization inspects active application rows against job state. A failed queue job, a finished job whose business run never completed, or a stale missing job can change the run to failed. The missing/untracked path has a grace period (default 300 seconds). A client can retry an eligible failed run through its retry endpoint. The retry path resets stale run output state and enqueues work again. Fetching a list or detail can therefore reconcile stale state. Do not describe the pipeline as guaranteeing exactly-once external calls. A model response, file upload and database commit are separate operations.

Repository references include `packages/dal/src/dal/database.py`, `packages/dal/src/dal/models`, `packages/dal/src/dal/storage`, `packages/jobqueue/src/jobqueue/procrastinate_app.py`, `packages/jobqueue/src/jobqueue/jobs/pogrn_recovery`, `packages/pogrn/src/pogrn/api/rerun.py`, `packages/pogrn_international/src/pogrn_international/persistence`.

<a id="section-9"></a>

## 9. How do you deploy the frontend on Azure AKS, and how do workloads get access?

**Spoken answer.** “We package the frontend, API and worker as three independent images from one repository. For the frontend, a multistage build compiles Next.js, then a smaller runtime stage starts our Node server. We hand off an image, port, health route and configuration contract for deployment. In Azure the frontend can route through APIM, while the Python services access PostgreSQL, Azure Files, Key Vault and the document services they need.”

### What goes into each container?

| Workload | Image and entry point in this checkout | What its health signals establish |
|---|---|---|
| Frontend | Node 24 slim. `npm ci` uses the lockfile, `npm run build` compiles the app, and the runner installs production dependencies and copies `.next`, public files, scripts, the custom server and helpers. On startup it writes runtime config, then launches `node server.js` on port 3000. | Its own `GET /health` checks the frontend and calls upstream API `/health` with gateway headers and a four-second timeout. It responds 200 or 503 with individual checks. A failing frontend check can therefore reflect the upstream route. |
| API | A uv/Python 3.13 builder syncs locked API dependencies including workspace packages. The Python slim runner creates runtime directories and executes the `api` entry point, which starts Uvicorn/FastAPI on port 8000. | Lifespan validates SAML configuration, initializes the DB, verifies storage, opens Procrastinate and prepares prompts. `GET /health` reports process metadata. `GET /ready` returns a ready response once serving. The latter performs no fresh DB query on each call. |
| Worker | A separate uv builder syncs the jobqueue package and domain dependencies. The image includes the prompt assets used by jobs. The Python runner starts `packages/jobqueue/worker.py`. Port 5000 serves probes. | `GET /health` checks the listener. `GET /ready` requires a ready flag and a successful database check. Startup initializes the DAL with migrations disabled and checks storage before consuming jobs. |

**What is handed off?** The Dockerfiles illustrate `docker buildx build --platform linux/amd64 -f frontend/Dockerfile ... .` with the repository root as context, an ACR image tag and a separate push. The API and worker have equivalent Dockerfiles. Azure Container Registry stores images. AKS runs the workloads. The deployment guide assigns packaging, required ports, probes and runtime requirements to the application team and Helm/gateway configuration to the Air India platform team. The available material supports describing that contract. Replica counts, ingress implementation, Helm values and actual rollout history require the platform artifacts.

**What can change after building?** Next.js has build-visible public variables. The startup script also writes `public/runtime-config.js` with `NEXT_PUBLIC_API_URL` and the effective public auth mode so the browser can pick up runtime values. `UPSTREAM_API_BASE_URL` and `APIM_SUBSCRIPTION_KEY` are server-side proxy inputs. The proxy prefers the configured key and contains a server-side fallback in this revision. Providing a deployment secret allows rotation without rebuilding. The fallback value has no place in an interview upload. If sign-in links point at the wrong site after a rollout, check the configured public app URL, frontend runtime auth mode and the Entra service-provider callback address together.

**Where can a large upload fail?** The browser uploads over HTTP through the frontend proxy and, on the Azure route, a gateway. App-side validation checks size/type and allows ZIPs for relevant run uploads. A gateway can reject a body before FastAPI sees it. The application handoff calls for communicating expected sizes and timeout requirements to the gateway owner. If a run was never created, correlate the request across those hops before debugging OCR.

### How does a pod use Key Vault without a user signing in?

In AKS workload identity, a projected Kubernetes service-account token can be exchanged through Microsoft Entra federation for a token for the intended Azure resource. The SDK credential chain can use `AZURE_TENANT_ID`, `AZURE_CLIENT_ID` and `AZURE_FEDERATED_TOKEN_FILE` available to the workload. The signed-in finance user’s session serves the API. A worker can keep processing after that user closes the browser because the worker has its own workload credentials. [Microsoft Learn on AKS workload identity](https://learn.microsoft.com/en-us/azure/aks/workload-identity-overview)

| Consumer | How it resolves configuration and authenticates | Typical failure to explain |
|---|---|---|
| API/worker → PostgreSQL | DAL prefers `DATABASE_URL`, then the full DB URL from the configured vault, then a composed URL using configured/pinned components. `DATABASE_AUTH_MODE` can override vault/default mode. In `azure_workload_identity` mode, the provider obtains an Entra token for Azure PostgreSQL, caches it with a five-minute refresh margin, and injects it as the password when SQLAlchemy opens a connection. Procrastinate uses its own psycopg connector with token-aware connection arguments. | A valid identity still needs a database principal and SQL privileges. A queue connector can fail independently of an existing ORM connection. Local Compose supplies password-mode PostgreSQL. |
| API/worker → Azure Files | `STORAGE_BACKEND` can select local storage. Azure mode resolves share configuration, reads the storage account access key from Key Vault and uses Azure's File Share SDK with shared-key credentials. It verifies connectivity. | A successful vault lookup proves access to the key. The configured account and share must also be reachable, and the account must permit shared-key authorization. |
| OCR worker → Azure Document Intelligence | Resolve the endpoint from the `AZURE-DI-ENDPOINT` vault secret. Build `DefaultAzureCredential` for the configured identity, verify access to Document Intelligence, then submit document analysis. Key Vault Secrets User and Cognitive Services User are the roles named in repo guidance for the respective resources. | Missing federated identity inputs, endpoint lookup denied, invalid endpoint and missing OCR data-plane permission have different remedies. |
| API → SAML configuration | Public app URL and tenant ID can be explicitly configured or resolved from the relevant Key Vault settings. They determine the service-provider URLs and Entra IdP URLs. The optional application ID and IdP signing certificate configuration support the identity-provider setup. The server validates signed assertions, issuer, conditions, subject/request correlation and replay state, then looks up an active application user. | A valid Entra identity can still be refused if the user is missing or inactive in Recon AI. A callback URL or certificate mismatch fails earlier. |
| POGRN worker → Gemini gateway | With no direct Google API key, the worker obtains the configured Apigee credential via Key Vault and sends it on Vertex-style Gemini requests. | Vault authorization, gateway authentication, model response parsing and model throttling are separate failure stages. |
| Frontend → APIM | Node reads its server-side upstream configuration, builds the API URL and adds `Ocp-Apim-Subscription-Key` when a key is resolved. It also forwards the caller’s session identity. | A gateway subscription failure can occur before FastAPI receives or validates a user's JWT. |

The DAL's general database/SAML vault resolver uses a token-authenticated REST lookup and has fallback behavior for some database settings. The OCR, Files and Gemini integrations use Azure Identity and Key Vault Secrets clients for their specific lookups. Missing a required OCR endpoint or gateway key is a configuration failure. Secrets, endpoints and identity selectors serve different purposes even if the deployment stores all three in a vault. [Azure Key Vault Python client example](https://learn.microsoft.com/en-us/azure/key-vault/secrets/quick-create-python)

**How does local development differ?** Compose starts PostgreSQL 16, local file storage, Google OCR selection and password auth by default. It mounts runtime directories and Google application credentials for the Python services. The frontend points upstream at the local API service. Entra SAML and hybrid are application auth modes. The configured mode determines which sign-in flow users see. In Azure the same application code can select workload-identity DB auth, Azure Files, Azure OCR and the Gemini gateway.

Repository references include `frontend/Dockerfile`, `frontend/scripts/write-runtime-config.sh`, `frontend/app/health/route.ts`, `api/Dockerfile`, `worker/Dockerfile`, `packages/jobqueue/worker.py`, `packages/dal/src/dal/keyvault_config.py`, `packages/dal/src/dal/azure_postgres.py`, `packages/contextract/src/contextract/azure_runtime.py`, `doc/AIX_DEPLOYMENT.docx`.

<a id="section-10"></a>

## 10. How do you write, test and operate this system?

**Spoken answer.** “We keep document interpretation, reconciliation policy, persistence and reporting in distinct packages. It means we can show that a quantity check works with a small unit test and separately test how the API queues a run or the workbook labels that result. When a reviewer questions a verdict, we can follow the same boundaries in reverse.”

### Which libraries do you use and why?

| Boundary | Libraries, packages and responsibilities |
|---|---|
| Web UI | Next.js 16, React 19 and TypeScript supply routing, rendering and interactive components. Tailwind and Radix support styling and accessible primitives. Lucide supplies icons. Native fetch handles HTTP, PDF.js renders source pages, and the spreadsheet viewer consumes server-provided preview data. |
| HTTP and authentication | FastAPI routes/dependencies, Pydantic validation, Uvicorn server, Starlette middleware and multipart parsing. PyJWT signs/verifies app tokens. lxml parses the SAML XML and SignXML verifies the signatures. |
| Persistence and dispatch | SQLAlchemy ORM, psycopg, Alembic and Procrastinate. Application repositories handle domain data. The queue moves job IDs and callable arguments between services. |
| File extraction and reports | Internal `contextract` adapts Google Document AI or Azure's Document Analysis client. `filextract` reads worksheets and delimited data. openpyxl reads/writes XLSX and styles reports, xlrd reads supported legacy sheets, pypdf handles PDF operations such as page counts, and `bboxsearch` locates evidence. |
| LLM orchestration | Internal `llmextract` builds structured extraction steps, `llmhelpers` defines call configs and suggests checks, LangChain adapters handle generic calls, and `google-genai` implements the POGRN multimodal client. Domain packages own prompts, normalization and business decisions specific to their workflows. |
| Policy and visibility | `rulecompiler` handles rule-pattern code generation. `reconengine` executes generic comparisons and computed expressions. `pogrn` owns domestic/repair rules, `pogrn_international` owns import-specific rules and reuses selected domestic checks and report builders. `assets` owns shared report branding. `logger` wraps Loguru. |
| Toolchain | A uv workspace and `uv.lock` link Python packages, with package metadata targeting Python ≥3.11 and production image builds using 3.13. Frontend npm builds use its package lock. Ruff checks Python style and imports. ESLint checks frontend code. Pytest and Node tests exercise behavior. |

**How would you add a new document type?** Start with the business role and the fields a downstream check needs. For a flat sheet, try the tabular extractor against representative workbooks and verify the schema and cell spans. For a new PDF layout that fits an existing processor, configure its prompt/schema and test the extracted object against the consumer. If a new extraction algorithm or mandatory business rule is necessary, put it in the owning package, wire it through the processor or domain worker, and verify the API serialization, source evidence and report output. Include at least one missing-field case so the new path cannot earn a pass from incomplete inputs.

**What are the coding conventions?** Put behavior close to the owning feature. Keep payment logic deterministic where inputs permit, isolate cloud I/O behind provider/storage clients and inject DB sessions at the boundary. Use narrow functions, intention-revealing names and actionable stage-level errors. The repo guidance favors short functions and cohesive modules. Some orchestration files are substantially larger. Backend JSON uses snake_case. The frontend has per-domain API/types and camelCase view models. Updating a verdict or field means checking API serialization, downstream reuse, UI badges, spreadsheet labels and tests together.

### Which tests would catch an incorrect payment recommendation?

- Start with the smallest counterexample: two GRNs at the same PO position summing to eight for a ten-unit invoice. Assert the quantity check, raw verdict and report category. Separately test missing evidence, threshold boundaries, low-confidence matches, multiple positions on one PO and a failed model response.
- For international work, verify that every extraction is accounted for before comparisons start, that a missing tax invoice produces a stopped entry, and that passing domestic checks cannot override failed clearing evidence. Protect source file and page references when parsing or merging changes.
- Exercise the API/worker boundary with scoped file IDs, malformed inputs, enqueue failures, concurrent rerun attempts and artifact retrieval. Tests cover file authorization, POGRN recovery, Azure File Share, OCR runtime, PostgreSQL token auth and worker readiness. Frontend tests cover proxy headers/method policy, sanitized errors and auth-mode behavior.
- The [domestic extraction eval](#section-12) already measures identifier, currency and numeric field accuracy and line matching against labeled PDFs. Measuring incorrect payment approvals would require separate end-to-end cases with expected business verdicts. Production accuracy, cost reduction, latency and volume require production measurements.

**How would you run checks locally?** From the repository root use `uv sync`, then `uv run pytest packages/pogrn/tests` or `uv run pytest packages/pogrn_international/tests` for domain work. Use `uv run pytest packages` for broader coverage and `uv run ruff check packages/` for linting. In `frontend/`, use `npm ci`, `npm test`, `npm run lint`, and `npm run build`. Integration tests requiring live credentials are distinct from offline mocked or deterministic tests. A local stack can be started with `docker compose up --wait`. Inspect service logs with `docker compose logs -f`.

### How would you debug a real issue?

| Interview scenario | Investigation and interpretation |
|---|---|
| **“I clicked Run and it stays pending.”** | First distinguish a failed create request from a persisted run. Get its public ID, status and job ID from the run detail. Confirm the worker is ready, is listening on the enqueueing service's queue name and can connect to the same PostgreSQL database. Inspect queue state and worker logs before retrying. For POGRN, status synchronization accounts for stale missing/failed jobs. The failed-run retry path validates original files and claims the run to avoid duplicate reruns. |
| **“It is running but no invoice results appear.”** | Locate the last stage. Google batch OCR can schedule delayed polls with an operation ID and a maximum poll count. The shared model client may be throttling, retrying a transient error or retrying bad JSON. An international run also waits for all inputs before pair checks. Compare source counts, stage timings and queue state. Repeated browser refreshes do not advance the worker. |
| **“Key Vault denied access.”** | Identify the exact lookup (DB setting, SAML setting, share key, OCR endpoint or model gateway key). Check the intended client/tenant and whether a projected token is available. Distinguish token acquisition, vault networking, secret existence and data-plane authorization. After a successful lookup test the next service separately. Record stage, status and request ID. The value itself is unnecessary. |
| **“The run completed but the report is missing.”** | Determine expected format: domestic download is Excel, international default download is JSON and its Excel URL is separate. Check the org-scoped run, filename, result storage key and the corresponding object in the active backend. Compare worker save logs with the DB update. A file visible in a worker temp directory does not imply an API pod can retrieve it. Check the per-run download, independent of the Reports landing page. |
| **“Why did this invoice get rejected?”** | Trace raw verdict and reasons → failed layer → matched order and position → invoice/PO/GRN values and tolerance → original sheet row or PDF page. For a currency mismatch inspect the extraction and normalization before changing the tolerance. If an import tax-vs-PO result passed, also examine Step 1 and the commercial/BoE links. This identifies whether the reviewer needs corrected evidence or engineering needs an extraction or policy fix. |
| **“The website loads but all API calls fail.”** | Check frontend `/health`, which exercises its upstream path. Use the request ID to compare frontend proxy and API logs. A missing/rejected gateway credential, unreachable upstream, invalid user session and a role denied on a specific route imply different work. A healthy API process does not prove a particular user can download a particular run. |

### What tradeoffs would you discuss in a system-design interview?

**Scaling.** Separate containers permit independent scaling. Within a POGRN run, bounded invoice concurrency and a shared per-client limiter keep one batch from issuing unbounded calls. The domestic/import configuration defaults are five concurrent invoices and 120 Gemini requests per minute. Actual provider quotas and achieved throughput need measurement. More worker replicas can multiply concurrent clients, database connections, OCR calls and remote file reads. To find a bottleneck, compare queue wait, extraction time, model latency, throttles, report generation and storage time per run.

**Cost and correctness.** Parse Excel directly, scope model context to relevant rows/page ranges, reuse valid cached extraction, and compare inputs deterministically where possible. Each additional model attempt can cost tokens and introduce variation. A model answer that parses as JSON can still pick the wrong PO position, so retain row identities and check-level evidence. If asked for improvements, evaluate changes against labeled mismatches and false approvals before claiming better accuracy. [Google documentation on structured output and validation](https://ai.google.dev/gemini-api/docs/structured-output)

**Operations and audit.** The proxy and API carry request identifiers, the queue has job identifiers, and run records have public identifiers. Use them at their respective boundaries. Source/page provenance, debug artifacts, line matches, reasons, usage summaries and workbook/JSON outputs support review. The existence of structured logs does not establish a particular dashboard, retention period, distributed tracing deployment or service-level objective.

**Personal contribution.** For “what did you personally build?”, identify a change you actually owned, the failing case, the implementation decision and the evidence that it worked. The short-receipt and missing-tax examples explain team behavior. They are not personal incident reports. For “what would you change?”, a defensible proposal is to measure queue wait and false approvals per workflow or enforce a deployment-managed proxy credential. Present it as a proposal.

Repository references include `pyproject.toml`, `frontend/package.json`, `AGENTS.md`, `packages/jobqueue/tests`, `packages/pogrn/tests`, `packages/pogrn_international/tests`, `packages/dal/tests`, `frontend/lib/server/__tests__`. SQLAlchemy documents the session lifecycle and concurrency model in its [session guide](https://docs.sqlalchemy.org/en/20/orm/session_basics.html).

<a id="section-11"></a>

## 11. Which APIs are exposed and who can call them?

**Spoken answer.** “FastAPI owns authentication, uploads, processors, documents, process definitions, generic and batch runs, organizations, users, and both PO/GRN workflows. The browser usually reaches those operations through one Next.js proxy. The tables give the exact API method and path, what the operation does, and its entry-level permission.”

The mounted OpenAPI schema and the checked-in API description agree on all **115 application method/path combinations** in this revision. Both GET and POST on the SAML single-logout callback count. FastAPI also serves the framework routes listed after the tables. The role column comes from route dependencies and handler checks. The gateway can separately restrict access. Object visibility, status checks and organization scope can further narrow an authorized operation.

| Access term | Meaning |
|---|---|
| Open | No authenticated Recon AI session required at handler entry. Sign-in and assertion endpoints still verify credentials or protocol inputs. |
| User | Requires an active application user. Per-resource scoping and additional checks apply where implemented. |
| Admin | Either organization admin or super admin, with resource scope where applicable. |
| Org admin | Requires the specific `org_admin` role. |
| Super admin | Requires the specific `super_admin` role. |

### Service health and user sessions

| Method and path | Access | Purpose |
|---|---|---|
| `POST /api/auth/login` | Open (password mode enabled) | Authenticate and issue an application JWT. |
| `GET /api/auth/me` | User | Get current user information from JWT token. |
| `POST /api/auth/saml/acs` | Open | Validate Microsoft Entra's SAML response and create a Recon AI session. |
| `GET /api/auth/saml/login` | Open | Redirect to Entra with a correlated service-provider login request. |
| `GET /api/auth/saml/logout` | Open | Clear the Recon AI session and redirect to Microsoft Entra logout. |
| `GET /api/auth/saml/metadata` | Open | Return Recon AI service provider metadata for Microsoft Entra. |
| `GET /api/auth/saml/sls` | Open | Handle SAML single logout callbacks and clear local session cookies. |
| `POST /api/auth/saml/sls` | Open | Handle SAML single logout callbacks and clear local session cookies. |
| `GET /api/auth/session` | User | Return public user metadata for frontend session hydration. |
| `POST /api/auth/superadmin/login` | Open (super-admin credentials) | Authenticate an active super_admin user with email/password. |
| `GET /health` | Open | Return service status, version and timestamp. |
| `GET /ready` | Open | Return API readiness after startup. |

### Files and document processing

| Method and path | Access | Purpose |
|---|---|---|
| `GET /api/documents` | User | List documents with optional filtering and pagination. |
| `POST /api/documents/upload` | User | Create a processing document for an existing file ID and chosen processor. |
| `GET /api/documents/{document_id}` | User | Get a document by ID (public_id). |
| `DELETE /api/documents/{document_id}` | User | Delete a document. |
| `GET /api/documents/{document_id}/compiled-rules-schema` | User | Get the compiled rules schema for a document. |
| `GET /api/documents/{document_id}/download` | User | Download a document file. |
| `GET /api/documents/{document_id}/extracted-schema` | User | Get the extracted schema for a document. |
| `PATCH /api/documents/{document_id}/instructions` | User | Update document processing instructions without triggering reprocessing. |
| `PATCH /api/documents/{document_id}/name` | User | Update document name. |
| `GET /api/documents/{document_id}/preview` | User | Preview a document file (without download attachment header). |
| `GET /api/documents/{document_id}/reconciliation-schema` | User | Get the reconciliation schema for a document. |
| `GET /api/documents/{document_id}/results/{filename}` | User | Download a processing result file with ETag-based caching. |
| `POST /api/documents/{document_id}/retry` | User | Retry processing for a document in pending, processed, or failed status. |
| `GET /api/documents/{document_id}/spreadsheet-preview` | User | Return a server-side spreadsheet preview for tabular document files. |
| `GET /api/files` | User | List files for the current organization. |
| `POST /api/files/upload` | User | Upload a file for later use in documents or reconciliation runs. |

### Computed fields

| Method and path | Access | Purpose |
|---|---|---|
| `GET /api/documents/{document_id}/computed-fields` | User | Get all computed fields for a document. |
| `POST /api/documents/{document_id}/computed-fields` | User | Create a new computed field for a document. |
| `POST /api/documents/{document_id}/computed-fields/validate` | User | Validate an expression and return dependencies. |
| `PUT /api/documents/{document_id}/computed-fields/{field_path}` | User | Update an existing computed field. |
| `DELETE /api/documents/{document_id}/computed-fields/{field_path}` | User | Delete a computed field. |

### Processors and prompts

| Method and path | Access | Purpose |
|---|---|---|
| `GET /api/processors/` | User | Get all processors visible to the current user's organization. |
| `POST /api/processors/` | Admin | Create a new processor configuration. |
| `GET /api/processors/by-name/{name}` | User | Look up a visible processor by name. |
| `GET /api/processors/document-types/{document_type}` | User | Get all processors for a specific document type visible to the user. |
| `GET /api/processors/processor-types/{processor_type}/required-prompts` | Open | Get the required prompts for a specific processor type. |
| `GET /api/processors/prompts/available` | Open | List all available default prompt files. |
| `GET /api/processors/{processor_id}` | User | Get a single processor by public ID. |
| `PUT /api/processors/{processor_id}` | Admin | Update processor configuration. |
| `DELETE /api/processors/{processor_id}` | Admin | Soft delete a processor by setting is_active=False. |
| `POST /api/processors/{processor_id}/activate` | Admin | Reactivate a deactivated processor by setting is_active=True. |
| `GET /api/processors/{processor_id}/prompts` | User | Get all prompts for a processor with their content and metadata. |
| `POST /api/processors/{processor_id}/prompts` | Admin | Add a new prompt to a processor. |
| `DELETE /api/processors/{processor_id}/prompts/{prompt_name}` | Admin | Delete a prompt from a processor. |
| `DELETE /api/processors/{processor_id}/prompts/{prompt_name}/custom` | Admin | Reset a prompt to its default by removing the custom version. |
| `PATCH /api/processors/{processor_id}/prompts/{prompt_name}/rename` | Admin | Rename a prompt in a processor. |
| `PUT /api/processors/{processor_id}/prompts/{prompt_type}` | Admin | Update a specific prompt type for a processor. |

### Generic reconciliation processes

| Method and path | Access | Purpose |
|---|---|---|
| `GET /api/reconciliation-processes` | User | List reconciliation processes with optional filtering and pagination. |
| `POST /api/reconciliation-processes` | User | Create a new reconciliation process. |
| `GET /api/reconciliation-processes/dry-run/{job_id}` | User | Get the status and results of a dry run job. |
| `POST /api/reconciliation-processes/suggest-checks` | User | Get AI-powered check suggestions for two documents. |
| `GET /api/reconciliation-processes/{id}` | User | Get a reconciliation process by public UUID. |
| `PUT /api/reconciliation-processes/{id}` | User | Update a reconciliation process. |
| `DELETE /api/reconciliation-processes/{id}` | User | Delete a reconciliation process by public UUID. |
| `POST /api/reconciliation-processes/{id}/publish` | User | Publish a reconciliation process (change status from draft to published). |
| `POST /api/reconciliation-processes/{id}/unpublish` | User | Unpublish a reconciliation process (change status from published to draft). |
| `POST /api/reconciliation-processes/{process_id}/dry-run` | User | Execute a dry run of the reconciliation process. |

### Generic reconciliation runs

| Method and path | Access | Purpose |
|---|---|---|
| `GET /api/reconciliation-runs` | Org admin | List reconciliation runs for the organization. |
| `POST /api/reconciliation-runs` | Org admin | Create and execute a reconciliation run. |
| `GET /api/reconciliation-runs/documents/{document_id}/download` | Org admin | Download a run document. |
| `GET /api/reconciliation-runs/documents/{document_id}/extracted-data` | Org admin | Get extracted data JSON for a run document. |
| `GET /api/reconciliation-runs/documents/{document_id}/layout-html` | Org admin | Get layout HTML for a run document. |
| `GET /api/reconciliation-runs/documents/{document_id}/layout-text` | Org admin | Get layout text for a run document. |
| `GET /api/reconciliation-runs/documents/{document_id}/ocr-result` | Org admin | Get OCR result JSON for a run document. |
| `GET /api/reconciliation-runs/{run_id}` | Org admin | Get details of a specific reconciliation run. |
| `DELETE /api/reconciliation-runs/{run_id}` | Org admin | Delete a reconciliation run. |
| `POST /api/reconciliation-runs/{run_id}/cancel` | Org admin | Cancel a running reconciliation run. |
| `GET /api/reconciliation-runs/{run_id}/log` | Org admin | Get the reconciliation run log file. |
| `POST /api/reconciliation-runs/{run_id}/retry` | Org admin | Retry a failed or cancelled reconciliation run. |

### Prepared documents and batch runs

| Method and path | Access | Purpose |
|---|---|---|
| `GET /api/batch-reconciliation-runs` | Org admin | List batch reconciliation runs for the organization. |
| `POST /api/batch-reconciliation-runs` | Org admin | Create a batch reconciliation run from a zip file. |
| `POST /api/batch-reconciliation-runs/from-store` | Org admin | Create a batch reconciliation run from pre-processed document store documents. |
| `GET /api/batch-reconciliation-runs/{batch_id}` | Org admin | Get details of a specific batch reconciliation run. |
| `DELETE /api/batch-reconciliation-runs/{batch_id}` | Org admin | Delete a batch reconciliation run and its document mappings. |
| `GET /api/batch-reconciliation-runs/{batch_id}/documents/{doc_id}/download` | Org admin | Download the original file for a batch document. |
| `GET /api/batch-reconciliation-runs/{batch_id}/documents/{doc_id}/extracted-data` | Org admin | Get extracted data JSON for a batch document. |
| `GET /api/batch-reconciliation-runs/{batch_id}/documents/{doc_id}/layout-html` | Org admin | Get layout HTML for a batch document. |
| `GET /api/batch-reconciliation-runs/{batch_id}/log` | Org admin | Get the batch reconciliation run log file. |
| `GET /api/batch-reconciliation-runs/{batch_id}/preview-runs` | Org admin | Preview which reconciliation runs would be created from a batch. |
| `POST /api/batch-reconciliation-runs/{batch_id}/retry` | Org admin | Retry a batch from its current point in the pipeline. |
| `GET /api/recon-documents` | Org admin | List recon documents for the current organization. |
| `POST /api/recon-documents/upload` | Org admin | Upload a single file and create a ReconDocument. |
| `POST /api/recon-documents/upload-zip` | Org admin | Upload a zip file and create multiple ReconDocuments. |
| `GET /api/recon-documents/{doc_id}` | Org admin | Get a single recon document by public ID. |
| `DELETE /api/recon-documents/{doc_id}` | Org admin | Delete a recon document by public ID. |
| `POST /api/recon-documents/{doc_id}/retry` | Org admin | Retry preparation for a failed recon document. |

### Organizations and users

| Method and path | Access | Purpose |
|---|---|---|
| `GET /api/organizations` | Super admin | List all organizations. |
| `POST /api/organizations` | Super admin | Create a new organization. |
| `GET /api/organizations/{org_id}` | Super admin | Get organization details by public UUID. |
| `PUT /api/organizations/{org_id}` | Super admin | Update organization by public UUID. |
| `DELETE /api/organizations/{org_id}` | Super admin | Soft delete organization by deactivating it (by public UUID). |
| `GET /api/users` | Admin | List users. super_admin sees all, org_admin sees only own org. |
| `POST /api/users` | Admin | Create a new user. super_admin can create in any org, org_admin only in own org. |
| `GET /api/users/{user_id}` | User (self or authorized admin) | Get user by public UUID. Users can view themselves, admins based on access. |
| `PUT /api/users/{user_id}` | User (self or authorized admin) | Update user by public UUID. Self-update limited, admins have full access. |
| `DELETE /api/users/{user_id}` | Admin | Soft delete user by public UUID by deactivating. |

### Domestic and repair order runs

| Method and path | Access | Purpose |
|---|---|---|
| `GET /api/pogrn-runs` | User | List POGRN runs for the current user's organization. |
| `POST /api/pogrn-runs` | User | Create and execute a POGRN reconciliation run. |
| `GET /api/pogrn-runs/{run_id}` | User | Get a POGRN run by public ID. |
| `DELETE /api/pogrn-runs/{run_id}` | User | Delete a POGRN run. |
| `GET /api/pogrn-runs/{run_id}/download` | User | Download the result Excel file for a POGRN run. |
| `POST /api/pogrn-runs/{run_id}/retry` | User | Reset a failed POGRN run and enqueue it again with the original documents. |

### International runs and evidence

| Method and path | Access | Purpose |
|---|---|---|
| `GET /api/pogrn-international-runs` | User | List import runs and their summaries. |
| `POST /api/pogrn-international-runs` | User | Validate import input roles, create the run and enqueue it. |
| `GET /api/pogrn-international-runs/{run_id}` | User | Read import run status, summary and result metadata. |
| `DELETE /api/pogrn-international-runs/{run_id}` | User | Delete the selected import run. |
| `GET /api/pogrn-international-runs/{run_id}/clearing-validation` | User | Read clearing validation, invoice groups and supporting checks. |
| `GET /api/pogrn-international-runs/{run_id}/clearing-validation/{source_file}/artifacts/{artifact_key}` | User | Download a named evidence JSON for a clearing source file. |
| `GET /api/pogrn-international-runs/{run_id}/download` | User | Download the full import result as JSON. |
| `GET /api/pogrn-international-runs/{run_id}/download-excel` | User | Download the import reconciliation workbook. |
| `GET /api/pogrn-international-runs/{run_id}/extractions` | User | List persisted logical document extractions and source references. |
| `GET /api/pogrn-international-runs/{run_id}/extractions/{extraction_id}/line-item-merge-groups` | User | Download line-item merge group report for a specific extraction (standalone tax invoice). |
| `POST /api/pogrn-international-runs/{run_id}/retry` | User | Requeue an eligible failed import run using its original documents. |

### Which additional HTTP routes should I know about?

FastAPI's framework routes are `GET/HEAD /openapi.json` (machine-readable schema), `GET/HEAD /docs` (Swagger UI), `GET/HEAD /docs/oauth2-redirect` (helper page) and `GET/HEAD /redoc` (ReDoc). These are outside the 115 OpenAPI application operations. Upstream gateway exposure is deployment-specific. Frontend page routes and the worker's health endpoints are separate service surfaces described in sections 2 and 9. The API middleware handles allowed methods and CORS preflight according to route and origin settings.

**What does an API consumer need beyond the verb and path?** A file upload returns the public file identifier in the response's `id` field. The subsequent run or document request sends that identifier as `file_id`. Org scope is derived from the authenticated user. A processing document references its processor, while a domestic run references its invoice, reference and proof files directly. JSON status/detail responses, streamed source documents and Excel/JSON attachments require different client handling. Processor collection URLs include the trailing slash shown in the table.

Repository references include `packages/api/src/api/main.py`, `packages/api/src/api/routes`, `packages/api/src/api/dependencies.py`, `packages/pogrn/src/pogrn/api/router.py`, `packages/pogrn_international/src/pogrn_international/api/router.py`, `doc/api_description.yaml`.
<a id="section-12"></a>

## 12. How do we evaluate Gemini’s domestic invoice extraction?

**Spoken answer.** “We keep a sanitized invoice PDF alongside a reviewed JSON answer key. A command-line runner sends the PDF through the same Gemini extractor we use for domestic invoices. Python then compares the returned fields and lines with the answer key. We report overall field accuracy, accuracy on critical fields, and how many invoice lines we found. The checked-in corpus has one two-line smoke case. We can use it to catch a regression on that invoice. A production accuracy claim would need a representative labeled set.”

### What exactly runs during an eval?

The runner loads the manifest, resolves the fixture paths and validates **all** expected labels before building the live extractor. It creates one shared Gemini client from the standard domestic config and processes cases sequentially. For each PDF it calls `extract_invoice_with_platform` with `workflow_type=domestic_pogrn`. This exercises the real PDF input, domestic prompt, invoice schema, pinned `gemini-3.1-flash-lite` client and extraction normalization described in section 4. The expected JSON goes to the scorer. Gemini receives only the extraction inputs, so its prediction is independent of the answer key.

The boundary ends at the extracted invoice. No PO or GRN sheet is needed. There is no separate OCR call, API request, database write, queue job, reconciliation verdict or business workbook in this run. The eval writes its own diagnostic files. This isolates questions like “did the prompt read the billed quantity correctly?” from “did the warehouse receive enough units?” The latter is covered by the receipt check in section 6. The same scope distinction applies to repair-order prompts and international tax or customs extraction, which have different inputs.

### What makes a valid test case?

The manifest lists a filename-safe case ID, paths to `invoice.pdf` and `expected.json`, and optional tags and metadata. The committed case is tagged `sanitized` and `smoke`. To add a case, place a sanitized PDF and its manually checked label under a distinct case ID, then add its paths to the manifest. The runner processes every listed case. Tags describe the input for later analysis.

| Label content | What the scorer looks for |
|---|---|
| Required header fields | `invoice_number`, `po_number`, `currency` and `total`. All four are critical. |
| Optional header fields | `vendor_name`, `invoice_date`, `bill_to_entity`, `ship_to_entity`, `currency_reasoning`, `subtotal`, `tax_rate` and `tax_amount`. A field contributes a comparison when it is present in the label. |
| Required `line_items` array | Each expected row needs a part number or description for matching, and keys for `qty`, `unit_price` and `line_amount`. All three numeric line fields are critical. The scorer adds a critical line-count check for every invoice. |

The loader rejects missing fixture paths, unknown label keys and malformed line structures. Both expected and predicted invoices pass through the domestic line-item shape normalizer before scoring. When labeling, omitting an optional field leaves it outside the score. Setting it to JSON `null` explicitly tests for a missing or blank value.

### How does the scorer handle formatting, rounding and reordered lines?

- **Text.** It trims text, collapses whitespace and compares case-insensitively. An invoice number with extra spaces at its ends can pass. A changed digit still fails. A labeled date or currency explanation is compared as text, so semantically equivalent wording or a different date format can fail.
- **Numbers.** A numeric label requires a numeric prediction. The default absolute tolerance is 0.01 and relative tolerance is zero. For an expected 100, a prediction of 100.005 passes and 100.02 fails. The string `"100"` also fails a numeric label. This tolerance concerns extraction accuracy and is separate from the business tolerance for comparing invoice and PO prices.
- **Line pairing.** For each expected line, the scorer first looks for an unused prediction with the same normalized part number. Duplicate part numbers are resolved by description similarity. If there is no part-number match, the best available description must reach 0.60 using Python’s `difflib.SequenceMatcher`. Each predicted row can be used once. Reordered rows can therefore match. Similar descriptions can still produce an ambiguous pairing because the algorithm processes expected rows in order.
- **Line contents.** After pairing, each labeled field is scored separately. A fuzzy description can establish a pair and still fail the stricter text comparison for the description field. A missing expected row or an extra predicted row contributes one failed critical `line_match` check. A count mismatch can also fail the separate `line_count` check.

### How do field accuracy, line F1 and the pass thresholds differ?

| Measure | Calculation and interpretation |
|---|---|
| Field accuracy | Total passed comparisons divided by total scored comparisons across the corpus, including line count and line-field or unmatched-row checks. A longer, more fully labeled invoice contributes more comparisons. |
| Critical accuracy | The same calculation restricted to critical checks. This makes an incorrect PO number or quantity visible even when numerous descriptive fields are correct. |
| Line precision and recall | Precision is paired rows divided by predicted rows. Recall is paired rows divided by expected rows. Counts are pooled across cases. Extra predicted rows reduce precision and missing expected rows reduce recall. |
| Line F1 | Harmonic mean of line precision and recall. It measures whether rows could be paired. Prices, quantities or totals within a paired row can still be wrong. |
| Case and run outcomes | A case passes when all its scored checks pass. The run passes when pooled field accuracy is **at least 95%** and pooled critical accuracy is **at least 98%** by default. The CLI reports line F1 separately. A run can meet both thresholds while listing some failed cases. |

**Worked example — can line F1 be perfect while the run fails?** Take the committed smoke label’s shape and simulate one wrong quantity in an otherwise exact prediction. Both expected rows still pair by part number, so precision, recall and F1 are all 1.0. Eleven labeled header fields, one line-count check and five fields on each of two lines give 22 comparisons. Field accuracy is 21/22, about 95.45%. Of the eleven critical checks, ten pass, about 90.91%. The default overall-field threshold passes and the critical threshold fails, giving a failed run. These numbers illustrate the scorer using a deliberately changed prediction. The 95% and 98% thresholds are acceptance criteria, not measured Gemini accuracy.

### How do you run it and investigate a regression?

Run the live eval from the repository root with the normal POGRN Gemini credentials available. The default manifest and thresholds match this explicit invocation.

```bash
uv run python packages/pogrn/scripts/run_domestic_extraction_eval.py \
  --manifest packages/pogrn/evals/domestic_extraction/manifest.json \
  --output-dir packages/pogrn/evals/domestic_extraction/out \
  --fail-under-field 0.95 --fail-under-critical 0.98 --numeric-tolerance 0.01
```

A completed scored run exits 0 when both thresholds pass and 1 when either misses. The standard output directory is ignored by Git. For a before/after prompt comparison, use different output directories and keep the PDF set, labels, model setting, tolerance and thresholds fixed.

| Artifact | Question it answers |
|---|---|
| `summary.json` | Did the run meet both thresholds? Which cases had failures, and what were the pooled scores? |
| `failures.md` | Which expected fields or lines disagreed with the prediction? Start here to find a concrete discrepancy. |
| `case_results.jsonl` | Which expected and actual row indices were paired, by which rule and similarity, and which field comparisons passed? Use it to distinguish a pairing error from an extraction error. |
| `predictions/<case_id>.json` | What did the production extractor return for that PDF? Compare its normalized invoice and available debug/error metadata with the source PDF and reviewed label. |

**What do the offline tests establish?** Run `uv run pytest packages/pogrn/tests/test_domestic_extraction_eval.py -v`. The tests exercise manifest and label validation, prevalidation before calling the extractor, normalization, numeric tolerance, reordered line matching, threshold decisions and artifact writing. The CLI test injects a fake extractor. These tests verify how the measurement works. A live run is what supplies an observation about Gemini.

**How would you build confidence beyond the smoke case?** Add reviewed, sanitized domestic examples spanning different layouts, scans, missing identifiers, repeated part numbers and multi-page invoices. Compare the same cases across prompt revisions and inspect critical failures individually. Repeated live runs can reveal model variability. If asked about payment safety, add a separate evaluation with PO/GRN evidence and labeled verdicts so extraction errors and reconciliation-policy errors can be attributed to their respective stages.

Repository references include `packages/pogrn/evals/domestic_extraction/manifest.json`, `packages/pogrn/scripts/run_domestic_extraction_eval.py`, `packages/pogrn/src/pogrn/evals/extraction/manifest.py`, `packages/pogrn/src/pogrn/evals/extraction/runner.py`, `packages/pogrn/src/pogrn/evals/extraction/scoring.py`, `packages/pogrn/src/pogrn/evals/extraction/models.py` and `packages/pogrn/tests/test_domestic_extraction_eval.py`.
