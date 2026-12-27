# Verification record

Updated December 18, 2026. This records bounded checks, not launch approval.

## Automated checks
Run the complete offline verifier from the repository root with Python 3.9+ and Node.js 18+:
```sh
python3 scripts/verify.py
```
This runs static page validation, the reviewed WebP metadata audit, Python regressions and offline Node tests. It installs nothing and makes no network calls. Run packaging separately in a clean or disposable working copy:
```sh
python3 scripts/build_static.py
```
The build refuses existing dist output; do not delete unreviewed output just to make it pass.

The most recently executed full regression suite passed 88 Python tests and four offline Node tests. Coverage includes local links and image sources, fragments, basic document structure, Arabic/ regional Arabic direction, review gates for active content and data collection, and static packaging safeguards. This does not establish comprehensive accessibility, security, or browser compatibility.

On November 12, a fresh copy of all five public pages and three artwork assets passed static checks, the full 24-test suite, and packaging. Every staged page and asset was byte-identical to its source. Embedded CSS literal image URLs were included in validation.

## Observed live browser checks
| Check | Evidence and scope |
| --- | --- |
| Desktop homepage rendering | Scrapbook artwork visibly loaded in Chrome on November 11. |
| Linked pages | Followed homepage to Arabic, Arabic to Privacy, Privacy back home, and home to Funding Transparency on November 11. |
| Homepage keyboard skip | Tab reached skip link first; Enter focused details; next Tab reached footer Editorial & safety on November 11. |
| Arabic keyboard skip | On November 12, Tab reached skip first and Enter focused main including the heading and introduction; desktop view showed no obvious clipping. |
| Funding keyboard skip | Tab reached skip link first; Enter focused main; next Tab reached footer Home on November 12. |

These observations used a remote desktop browser, not physical phones or a running screen reader.

On November 12, live Chrome DOM inspection confirmed `meta[name="referrer"]` has content `no-referrer` on Privacy, Editorial & Safety, and Funding Transparency. No outbound header capture was performed.

On November 12, after the execution environment recovered, a fresh 26-test regression run passed. All five current HTML pages also passed parser-level main/heading containment and safety checks. This pass did not rerun full asset packaging.

## Open verification work
- Mobile and tablet browser interaction, narrow widths, zoom and text enlargement.
- VoiceOver and TalkBack with real assistive technology.
- Arabic review by a qualified speaker.
- Current visual comparison against Denise's selected reference; successful loading is not proof of exact design fidelity.
- Network-level verification of referrer headers; DOM metadata alone does not prove every outbound request.
- Full keyboard traversal, focus visibility, back/forward behavior and broken-image recovery.
- Fresh checks after any later source change.

## Boundaries
Preserve the selected design, wording and typography. Keep fictional imagery and quotations labeled. Do not open story submissions or payments through this verification work. Do not alter DNS, domain or hosting settings. GitHub Pages at peopleforgaza.org is the current user-selected hosting; the linked VIII Site project is unrelated and must not be used for this project.

## Custom-domain packaging regression — November 12, 2026
The package helper previously omitted the repository's existing CNAME file. A regression reproduced the missing output before the fix. The helper now copies that file byte-for-byte when present and rejects symlinks, cleaning staged output on failure. Both new regressions pass alongside the existing suite (28 tests total). Tests also retain the existing no-CNAME behavior. This changes packaging only; DNS, CNAME source, hosting settings, public pages and design were not changed. A full current-assets package and live deployment were not exercised in this pass.

## Full package verification — November 12, 2026
Fetched the current five HTML pages, three WebP artwork assets, CNAME, checker, builder and regression tests from GitHub. Static validation, all 28 tests and a fresh package build passed. All nine packaged files (five pages, three assets and CNAME) were byte-identical to the fetched source. This closes the prior full-package verification gap for the custom-domain fix. No hosting settings or live deployment were changed or tested in this pass; mobile, assistive-technology and translation review remain open.

## Offline calculator checks — November 12, 2026
Run `node --test tests/payment-calculator.test.mjs` from the repository root with Node.js 18 or newer, in addition to the Python checks. No npm installation, credentials or network access is required. Three calculator tests passed on Node.js 24.22.1; the existing 28 Python tests also passed in this verification pass. The calculator tests cover normal allocation, integer rounding (including the reproduced large-input one-cent error), allocation conservation and rejected inputs/fees. Node.js 18 compatibility was not executed. These are offline preparation checks, not checkout, provider, webhook or payout tests. Payments remain disabled and no launch approval is implied.

## Narrow embedded browser preview — November 12, 2026
Opened the live `/preview/mobile.html` page in remote Chrome. Its 390px-wide iframe displayed the homepage's mobile header with links wrapping across two rows, introductory text and family artwork fitting the observed narrow view. Clicking Family Stories changed the iframe URL to `/#stories`. This verifies the fragment destination change, not complete scrolling/focus behavior or every section's layout. The preview is a desktop-browser iframe, not physical-phone, touch, zoom, VoiceOver or TalkBack testing. No new defect was confirmed and no visual changes were made. The broader mobile/tablet checks listed above remain open.

## Disabled payment configuration regression — November 13, 2026
The Node suite now contains four passing tests, including assertions that checkout and payouts stay disabled, the provider remains unselected, both approval requirements remain true, and the proposed allocation stays at 500/9500 basis points. In disposable local copies, independently enabling checkout, enabling payouts, removing provider approval or removing legal review caused the suite to fail. The original repository configuration was not changed. This verifies the test guard; it does not implement runtime authorization or a payment backend.

## Static Pages marker preservation — November 13, 2026
The packaging helper now preserves the existing `.nojekyll` marker when present, without creating one or changing Pages configuration. The new regression reproduced its omission before the fix; all 29 Python tests pass after the fix. The current GitHub builder and regression file were read back for verification. This is packaging evidence only; live deployment and a fresh full-assets package were not exercised in this pass.

## Missing-page recovery and root-relative links — November 13, 2026
Added `404.html` with the existing privacy-page styling, a keyboard skip link, English and Arabic home links, no scripts/forms, and no automatic redirect. Root-relative destinations support recovery from nested missing URLs on the existing custom-domain host. The checker previously treated `/index.html` and `/#main` as filesystem escapes; that false rejection was reproduced before fixing URL-to-package resolution. Encoded parent traversal remains rejected. The builder now includes the optional recovery page and rejects a symlink in its place.

Static validation, all 39 Python tests and four offline Node tests passed. A fresh temporary package contained all six public pages, three artwork assets and CNAME; every output file matched its staged input byte-for-byte. Existing pages, artwork, domain and hosting configuration were unchanged. The error page's styling matches the existing privacy page source, but browser rendering, actual missing-URL delivery/HTTP status, and physical-device accessibility were not tested. No live-deployment success is claimed.

## Hyperlink auditing review guard — November 13, 2026
The HTML standard defines the `ping` attribute on anchor/image-map links as hyperlink auditing, capable of secondary POST requests when a link is followed: https://html.spec.whatwg.org/multipage/links.html#hyperlink-auditing . The checker previously accepted synthetic tracking-link fixtures without raising a privacy-review error. It now requires review for this attribute, including relative endpoints, multiple endpoints and uppercase HTML syntax. The regression failed before the change and passed afterward; static validation, all 40 Python tests and four offline Node tests passed.

No current public page contained this attribute. This closes a regression-guard gap, not a confirmed visitor-data leak. No browser requests, actual tracking delivery or broader privacy certification were tested. Public content, design, hosting and disabled submission/payment status were unchanged.

## Focusable section destinations — November 13, 2026
Added `tabindex="-1"` to the four existing homepage article targets (purpose, stories, support and involved). This makes the destinations programmatically focusable for fragment navigation without adding them to the sequential Tab order. Existing details/skip target was already focusable. The change is limited to four attributes: removing the added attributes restores the original source exactly, preserving CSS, text, images, links and layout definitions. Guidance: https://design.max.gov/accessibility-skip.html .

Static validation, all 40 Python tests and four offline Node tests passed. This is a semantic navigation improvement, not a browser-reproduced defect or verified end-to-end focus fix. Live section focus, Back/Forward behavior, narrow-screen interactions and assistive-technology behavior still require browser/device testing. No scripts, submissions or payments were enabled.

## Hidden desktop artwork source selection — November 13, 2026
The homepage hides `.art` at widths up to 700px but previously exposed its full desktop image as an unconditional eager image candidate. Wrapped that unchanged image in `picture` with a matching `max-width:700px` source pointing to the existing 552-byte paper texture, already used by the mobile background. Wider screens retain the original desktop artwork fallback; narrow screens retain their existing separate family image and layout. No CSS, text, artwork files, alt text or image dimensions were changed. Removing the wrapper/source restores the preceding source exactly. Image source-selection guidance: https://html.spec.whatwg.org/dev/images.html .

Static validation, all 40 Python tests, four offline Node tests and a fresh temporary package passed. Both candidate assets and responsive source markup were present in the package, and every packaged file matched its staged input byte-for-byte. This verifies source/package preparation only. Actual `currentSrc`, network transfer savings, viewport-resize behavior, live rendering and physical-device behavior were not measured. Browsers without picture support retain the original image fallback. No hosting, intake or payment settings changed.

## Reviewed artwork metadata inspection — November 14, 2026
Inspected the RIFF/WebP structure of the current three reviewed artwork assets. Local Git blob hashes matched the current repository tree exactly:

| Asset | Git blob SHA | Chunks found |
| --- | --- | --- |
| `people-for-gaza-artwork.webp` | `10f9189f5823892c0ca4d0a21ed79174ed25c291` | VP8 only |
| `assets/family-scrapbook.webp` | `6a7438006498e8d8813b612f10586083e9e9ce20` | VP8 only |
| `assets/paper-texture.webp` | `ece4696aca73c78f3da76cd5269ad610b697b918` | VP8 only |

Container lengths and chunk boundaries were valid; none contained EXIF or XMP metadata chunks. No artwork was rewritten. This is bounded metadata evidence for these exact files, not evidence of family consent, image authenticity, absence of identifying visual content, or a working upload-sanitization pipeline. Future contributor media still needs the private intake and review workflow in `docs/story-readiness.md`. Static validation, all 40 Python tests and four offline Node tests also passed. No design, content, domain, hosting, intake or payment changes were made.

## Responsive image candidate validation — November 14, 2026
A synthetic picture with an existing fallback and a missing mobile `source srcset` previously passed the checker. The checker now extracts candidate URLs from `img` and `source` srcset attributes and applies the existing local-file, root-boundary and scheme checks to them. Regressions failed before the fix and passed afterward. URL extraction preserves commas inside URLs, handles trailing separators and does not split descriptors at parenthesized commas. It is not a full descriptor/conformance validator or browser media-query evaluator. Parsing reference: https://html.spec.whatwg.org/multipage/images.html#parse-a-srcset-attribute .

Static validation, all 44 Python tests, four offline Node tests and a fresh temporary package passed. The actual responsive texture and fallback artwork exist; no current visitor-facing missing image was found. This fixes a regression-check coverage gap, without changing public pages, images, design, hosting, intake or payment status. Live source selection and network savings remain unverified.

## Exact GitHub-source package verification — November 18, 2026
Reconstructed a fresh working directory from commit `e1c428fe56b45d1afe524eb9a6ed4f706a285ade`, checking each fetched text file against its Git blob hash. The three existing local artwork files also matched the corresponding GitHub blob hashes before use. Static validation, all 44 Python tests, four offline Node tests and a clean package build passed.

All 11 output files matched their repository blob hashes exactly: six HTML pages (including `404.html`), three reviewed WebP assets, `CNAME` and `.nojekyll`. Unlike earlier staged-input checks, this verifies exact equality to the repository snapshot, including both Pages control files. README now lists the optional recovery page already handled by the builder. No public design/content/assets or domain/hosting settings were changed. This is reproducible source/package evidence; it does not verify current live domain access, browser focus/rendering, physical devices or service launch readiness. Story intake and payments remain closed.

## Text-story approval preparation — November 18, 2026
Added an offline policy utility tying the exact title, body, display label and language to consent/editorial digests. Nine synthetic tests cover default rejection, matching records, changes to every public field (including a language change), withdrawal, channel restrictions, explicit review flags, private/unknown field rejection without value disclosure, deterministic key ordering and invalid text. No family biography, testimony, real contact data or actual approval record was added.

Static validation, all 53 Python tests, four offline Node tests and a fresh temporary package passed. The staged package remains the same 11 public files and excludes the preparation scripts and fixtures. Existing public pages, artwork, CSS, copy and hosting settings were unchanged. The utility performs no network, storage, intake or publication operation and is not integrated into a backend. These tests establish internal record-consistency checks only; they do not establish authentic consent, access control, safe rendering, safeguarding, live withdrawal handling or launch readiness. See `docs/story-readiness.md` for the remaining implementation requirements.

## Automatic repository verification — November 18, 2026
Added `.github/workflows/verify.yml` to run `scripts/verify.py` and `scripts/build_static.py` on pushes/pull requests to main and manual dispatch. The job uses a standard Ubuntu 24.04 runner, Python 3.12, Node 24, full-commit pins for the three official setup/checkout actions, read-only contents permission and checkout without persisted credentials. It skips private repositories before allocating a runner, uploads no artifacts/caches and performs no deployment. Current repository visibility was confirmed public; GitHub's current standard-runner billing documentation lists public-repository execution as free: https://docs.github.com/en/actions/concepts/billing-and-usage .

YAML and workflow constraints were checked locally; all 53 Python tests, four offline Node tests and a clean package build passed. The actual [Verify site run 44369063025](https://github.com/Dmaiori1/Peopleforgaza/actions/runs/44369063025) completed successfully for commit `6b83f5d941795dd726643e984387a15b29ff2536`; its job record confirms both offline-check and package steps succeeded. This verifies execution in GitHub, beyond local preparation. Existing Pages deployment remains separate; this does not add branch-protection gates or change hosting settings. Browser/device behavior, domain access, secure intake and payments remain outside this workflow's evidence. No design or public content was changed.

## Documented-version compatibility checks — November 18, 2026
Expanded the verification workflow to two explicit pairs: Python 3.9/Node 18 (the documented lower bounds) and Python 3.12/Node 24. Both run the same offline checks and reviewed-package build. Matrix fail-fast is disabled so each pair reports its own result. Existing public-only job condition, standard Ubuntu runner, pinned actions, read-only permission, disabled credential persistence and absence of artifact/cache uploads were retained.

Both jobs completed successfully in [Verify site run 44379302838](https://github.com/Dmaiori1/Peopleforgaza/actions/runs/44379302838) for commit `dc08fb41d83490aedcc89ee5b6b76fb91c13b2bc`. The job records confirm successful offline-check and package steps for each pair. YAML structure and the two exact matrix entries were also checked locally. The regression suite contains 53 Python tests and four Node tests. This closes the previously unexecuted lower-bound compatibility gap for these commands only; it does not establish all runtime combinations, recommend deployment on older runtimes, or verify browser/device behavior. No public pages, design, domain, hosting, intake or payment settings changed.

## Approved text HTML-field preparation — November 18, 2026
Added `approved_story_html_fields` to the offline story utility. It requires matching/current consent and review checks, then returns only the four allowed public text fields with HTML metacharacters and quotes escaped. It does not generate a page, create a layout, persist records or publish content. Five additional synthetic tests cover markup/quote encoding, Unicode and line-break preservation, rejection of missing/withdrawn/stale approvals, no mutation or private approval-field disclosure, and quote encoding in a prospective attribute value. Language validation and context-specific safe rendering remain caller responsibilities; returned values are not suitable for script, CSS, URL or unquoted-attribute contexts.

Static validation, all 58 Python tests and four offline Node tests passed locally. [Verify site run 44389852960](https://github.com/Dmaiori1/Peopleforgaza/actions/runs/44389852960) also completed successfully for the code/test commit `faaf3d2a9a545e8912071a86cf2e3b38689a4cc0`; the separate Pages run for that commit succeeded. No public page, artwork, typography, design or hosting settings changed. This is preparation for a future trusted backend/template integration, not verified real consent, an active story renderer or launch approval. Intake and payments remain closed.

## Inline-style asset validation — November 18, 2026
The checker previously ignored literal `url()` references in HTML `style` attributes, allowing a synthetic missing background image to pass. It now shares URL extraction between inline styles and embedded style blocks, then applies the existing local-file, scheme and root-boundary checks. Three new tests cover missing files, HTML-encoded quotes, uppercase syntax, multiple backgrounds, insecure URLs, encoded traversal, existing targets and ignored CSS comments. Missing-file and safety cases failed before the change and pass afterward.

Static validation, all 61 Python tests, four offline Node tests and a clean temporary package build passed locally. All 11 packaged files were byte-identical to the current local source. No current public page uses inline styles, so this closes a checker coverage gap rather than a confirmed visitor-facing broken image. No public HTML, artwork, design, domain or hosting settings changed. Literal extraction is not a full CSS parser: escaped URLs, external stylesheets, browser rendering and resource delivery remain outside these checks. Intake and payments remain closed.

## Post-change deployment and package check — November 18, 2026
Both [Verify site run 44400277317](https://github.com/Dmaiori1/Peopleforgaza/actions/runs/44400277317) and the separate [Pages run 44400278213](https://github.com/Dmaiori1/Peopleforgaza/actions/runs/44400278213) completed successfully for commit `8af1b71308d50aa93c987156200d033a6377d857`, closing the earlier queued-run status. A fresh temporary package was built against the current GitHub tree: all 11 output files matched their repository blob hashes. Synthetic unpublished files added under private, uploads, payments and an unreviewed asset path were excluded from output. These fixtures contained no real contributor data. This verifies the package allowlist, not confidentiality of files committed to the public repository or the separate Pages deployment's file set.

At approximately 5:14 PM Eastern, a remote Chrome attempt to open the homepage returned `net::ERR_HTTP2_PROTOCOL_ERROR`. Live rendering, focus, mobile source selection and missing-page delivery therefore remain unverified in this pass. This browser error does not establish a public outage or a domain/registrar cause. No public files, design, domain, hosting, submission or payment settings were changed.

## Duplicate-attribute validation — November 18, 2026
A synthetic link with `href="javascript:fixture()"` followed by a duplicate `href="#main"` previously passed the checker because conversion of parsed attributes to a dictionary discarded the earlier value. The checker now rejects duplicate attributes before relying on the surviving values. Two tests cover duplicate URLs (including mixed-case attribute names), image sources, IDs and inline styles, while allowing the same attribute on separate elements. The duplicate-attribute regression failed before the fix and passes afterward.

Static validation, all 63 Python tests, four offline Node tests and a clean temporary package build passed locally; all 11 packaged public files matched their local source byte-for-byte. The current public pages contain no duplicate attributes, so this fixes a validator flaw, not a reproduced visitor-facing exploit. No public page, artwork, typography, design, domain or hosting setting changed. This is a bounded parser review guard, not full HTML conformance/security validation or browser testing. Story intake and payments remain inactive.

## Current-package browser preview — November 18, 2026
Served a fresh copy of the reviewed static package using the temporary development preview; no public hosting settings or site files were changed. In remote Chrome at 1363px viewport width, selecting Family Stories changed the fragment to `#stories` and focused the stories article. Back and Forward changed the fragment history; the next Tab reached the Editorial & safety footer link. These observations do not establish general history focus/scroll restoration. The Arabic page also loaded through the existing language link.

In a temporary iframe set to 390px CSS width (375px document client width after its scrollbar), selecting Family Stories focused the stories article and the next Tab reached Editorial & safety. The document's measured scroll width equaled its client width (375px), with no horizontal overflow in that state. Each of the six mobile navigation links measured 44px high. The family image completed loading with natural width 546px and displayed width 351px. The hidden desktop image's actual `currentSrc` selected `assets/paper-texture.webp`, with loading complete and natural width 100px, confirming narrow source selection in this preview. Network transfer savings were not measured.

The temporary iframe, preview configuration and server were not committed or deployed, and the server was stopped afterward. This closes bounded local-browser focus and source-selection gaps for the current package only; it does not verify live-domain delivery, physical phones, touch, zoom, assistive technology, translations, all screen sizes, exact design fidelity or end-to-end removal/intake/payment workflows. No new defect was confirmed, and no visual/source change was needed.

## Pages control file-type safeguard — November 18, 2026
In disposable fixtures, replacing `CNAME` or `.nojekyll` with a directory previously produced an accepted package that silently omitted that control. The builder now rejects an existing non-file control with a clear error and cleans the incomplete output. A regression independently reproduced both omissions before the fix and passes afterward; original fixture directories remain intact. Existing regular files continue to be copied byte-for-byte, absent optional controls remain optional, and existing symlink rejection remains in place.

Static validation, all 64 Python tests, four offline Node tests and a clean temporary package build passed locally. The current repository's controls are regular files, and all 11 public package files remained byte-identical to their local source. This fixes a packaging failure mode, not a confirmed live-domain misconfiguration. No CNAME/marker content, public page, design, DNS or hosting setting was changed; intake and payments remain inactive.

## Narrow Arabic and recovery-page preview — November 19, 2026
Opened unchanged `ar.html` and `404.html` in temporary 320px-wide iframes using the development preview. The Arabic document exposed `lang="ar"` and `dir="rtl"`; its measured client/scroll widths both equaled 305px after the scrollbar. The recovery document's client/scroll widths both equaled 320px. No horizontal overflow was measured in these states.

Activating each page's skip link focused its main landmark. On the recovery page, the next Tab reached Return to the English homepage. Following the recovery page's Arabic home link loaded the Arabic page; browser Back returned that frame to the recovery page. These are bounded remote Chrome/iframe observations, not complete keyboard traversal, physical-device, touch, screen-reader or qualified translation testing. Opening `404.html` directly does not establish its delivery or status for missing live URLs.

No defect was confirmed and no public design/source change was needed. Temporary preview fixtures were not committed or deployed; the preview server was stopped after testing. Story intake and payments remain closed.

## Valueless-attribute diagnostics — November 19, 2026
Synthetic markup containing a valueless `http-equiv` or repeated valueless `id` attributes previously crashed the checker with AttributeError/TypeError. Parsed attribute values are now normalized from None to empty strings before string operations. Two regressions failed before the fix and pass afterward: validation continues to identify an unsafe URL after valueless metadata and reports repeated empty IDs without crashing. Duplicate-attribute and existing safety checks remain active.

Static validation, all 66 Python tests, four offline Node tests and a clean temporary package build passed locally. All 11 packaged public files matched their input byte-for-byte; no public source, design, artwork, domain or hosting setting changed. This fixes validator diagnostic handling, not a confirmed visitor-facing failure or full malformed-HTML conformance. Intake and payments remain inactive.

## Repeatable reviewed-image metadata audit — November 19, 2026
Added a read-only scanner for the three reviewed WebP assets and included it in `scripts/verify.py`. It validates top-level RIFF length/chunk boundaries/zero padding and flags EXIF/XMP chunks without decoding or printing payload contents. The implementation follows the [WebP container specification](https://developers.google.com/speed/webp/docs/riff_container). Eight synthetic container/file tests cover normal chunks, odd padding, malformed/truncated containers, metadata review, missing files and symlink rejection; one additional pipeline test checks that media failures stop later verification stages. Existing image files were not rewritten.

The current three assets passed. All 75 Python tests, four offline Node tests and a fresh package build passed locally; all 11 public output files matched their inputs byte-for-byte. In a disposable copy, adding a synthetic EXIF chunk to the family image caused the full verifier to fail before running test stages, without exposing the synthetic payload. No real contributor data was used, and no metadata leak was found in the current artwork.

This replaces a manual inspection step with a repeatable preflight guard. It is not a full WebP decoder, detector of all metadata/identifying content, upload sanitizer, consent check or secure intake pipeline. Unknown/nested payloads and identifying pixels still need independent review. Design, public pages, artwork bytes, domain, hosting, intake and payment settings remain unchanged.

## Null-byte URL diagnostics — November 19, 2026
Synthetic local links containing percent-encoded null bytes previously crashed path resolution with a ValueError, stopping validation. The checker now reports a fixed malformed-path error before filesystem resolution and continues checking other links without echoing the offending path. One regression independently exercises relative, root-relative, asset and directory-shaped paths; all four cases failed before the fix and pass afterward, including detection of a later unsafe link.

The complete offline verifier passed 76 Python tests and four Node tests. A clean temporary package contained 11 public files, all byte-identical to source. The current public pages contain no such malformed URLs: this fixes tooling diagnostics, not a reproduced visitor-facing failure. No public page, artwork, design, domain or hosting settings changed; intake and payments remain closed. Browser and physical-device checks were not rerun for this tooling-only change.

## Narrow privacy and funding-page preview — November 19, 2026
Opened the unchanged Privacy and Funding Transparency pages in temporary 320px-wide iframes in remote Chrome. Both documents measured 305px client and scroll widths after the scrollbar, with no horizontal overflow in the observed states. Activating each skip link focused its main landmark; the next Tab reached the footer's Return home or Home link, respectively. Both previewed page files matched their current repository blob hashes.

This was local development-preview interaction, not physical-phone, touch, zoom/text enlargement, screen-reader or live-domain testing. No defect was confirmed and no public source/design change was needed. Temporary iframe fixtures were not committed or deployed, and the preview server was stopped after testing. Story intake and payments remain closed.

## Automated public-navigation contracts — November 19, 2026
Two tests now read the six current public pages and verify regular-page reachability from the English homepage, a route home from every page (including recovery), and matching reciprocal English/Arabic/x-default alternate links. These preserve previously observed navigation behavior rather than claiming a new visitor-facing defect was fixed. The complete offline verifier passed 78 Python tests and four Node tests.

In separate disposable copies, changing the Arabic alternate to point to the English document and removing the Privacy page's outgoing links each caused the new tests to fail. The original pages were not edited. These are static navigation-graph and metadata checks, not browser history/focus, screen-reader, physical-device, translation-quality or live-delivery tests. Design, public content, hosting, intake and payment settings remain unchanged.

## Skip-link regression contract — November 20, 2026
The public-navigation suite now checks that the first anchor on each of the six public pages remains its skip link, targets an existing same-document fragment, and retains tabindex="-1" on that content destination. This protects the existing programmatic-focus markup without altering public pages or claiming a new visitor-facing fix.

The complete offline verifier passed 79 Python tests and four Node tests. Removing the Privacy page target's focusability in a disposable copy caused the new check to fail; the real page was unchanged. This is a source-level regression guard, not a fresh browser, keyboard, screen-reader or physical-device test. Design, public content, hosting, story intake and payment settings remain unchanged.

## Referrer-policy regression contract — November 25, 2026
A new source-level test checks all six public pages for a single no-referrer metadata declaration and rejects element-level referrerpolicy overrides other than no-referrer. This protects existing privacy markup; no current visitor-facing defect was found or public page changed.

The full offline verifier passed 80 Python tests and four Node tests. In separate disposable copies, removing the Privacy page declaration and adding an unsafe-url anchor override each caused the new test to fail. A clean package contained the same 11 public files, byte-identical to source. These are markup/package checks, not outbound request-header capture, browser or physical-device evidence; imported stylesheets, server headers and actual request behavior remain outside this test. Design, artwork, wording, domain, hosting, story intake and payments remain unchanged.

## Narrow editorial-page keyboard preview — November 25, 2026
Opened the unchanged Editorial & Safety page in a temporary 320px-wide iframe in remote Chrome. Its measured document client and scroll widths both equaled 305px after the scrollbar, with no horizontal overflow in that state. Pressing Enter on the skip link focused main; the next Tab reached Return home. The previewed HTML matched the current repository blob before use.

This is bounded development-preview evidence, not live-domain, physical-device, touch, zoom/text-enlargement, screen-reader or full keyboard-traversal verification. No defect was confirmed and no public page/design change was needed. The temporary iframe was not committed or deployed, and the preview server was stopped afterward. Intake, payments and hosting settings remain unchanged.

## HTML read-failure diagnostics — November 26, 2026
The static checker previously aborted with an uncaught exception when a root HTML entry contained invalid UTF-8, was a directory, or could not be read. One regression reproduced all three read-failure variants before the fix. The checker now records a fixed per-file failure and continues validating readable pages, while still returning failure overall. The denied-read variant uses a synthetic PermissionError injection rather than an operating-system permission claim.

The full offline verifier passed 81 Python tests and four Node tests. A separate invalid-UTF-8 CLI fixture returned failure, also reported a later unsafe URL, and emitted neither a traceback nor the synthetic exception/content marker. A clean package retained 11 public files byte-identical to source. This fixes development-tool diagnostics; the current public pages are readable UTF-8, and no visitor-facing defect was reproduced. Design, public content, artwork, domain, hosting, story intake and payments remain unchanged. Browser/device tests were not rerun for this tooling-only change.

## Desktop English/Arabic keyboard traversal — November 26, 2026
In the local development preview in remote Chrome, sequential native Tab input reached all 12 visible desktop-homepage links: the skip link, seven artwork navigation/story links, and four footer links. Activating the final Arabic link with Enter loaded the Arabic page. Five further Tab presses reached its skip link, two header links, and two footer links. Shift+Tab returned to English homepage; Enter loaded index.html. Observed focused elements matched those destinations, with no focus trap in these sequences.

The two previewed HTML files matched their current repository blob hashes before testing. This records keyboard reachability and language-page navigation only; it does not establish focus contrast/visibility, complete activation of every link, mobile/physical-device or screen-reader behavior, translation accuracy, current live-domain delivery, or exact design fidelity. No defect was confirmed and no public-source change was needed. The preview server was stopped afterward. Public design, content, artwork, domain, hosting, story intake and payments remain unchanged.


## Handled package-copy failure regression — November 27, 2026
A new synthetic packaging test writes partial output and raises an OSError during the second page copy. It verifies that the handled failure removes the incomplete dist directory, preserves every source page byte, and permits a clean retry with the exact four fixture pages. In a disposable copy, disabling cleanup made the new test fail at the partial-output assertion. The existing builder already handled this case correctly; this adds regression coverage, not a new defect fix.

The full offline verifier passed 82 Python tests and four Node tests. A clean temporary package retained 11 public files byte-identical to source. This covers a caught copy exception, not process termination, power loss, concurrent builds or live deployment recovery. No public page, design, artwork, domain, hosting, intake or payment setting changed; browser/device checks were not rerun for this test-only change.


## Local-link resolution failure diagnostics — December 2, 2026
A synthetic link targeting a self-referencing filesystem symlink previously aborted the static checker with RuntimeError. One regression reproduced the failure for relative, root-relative and directory-shaped URLs before the fix. Local target resolution now catches OSError/RuntimeError, reports a fixed per-page diagnostic without the failing path or exception payload, and continues checking later links. The fixture symlink remains unchanged. This is one development-tool defect, not three bugs or a reproduced visitor-facing failure; current public files contain no symlink loop.

The complete offline verifier passed 83 Python tests and four Node tests. A separate CLI fixture returned failure, reported both the resolution error and a later unsafe URL, and emitted neither a traceback nor the synthetic target marker. A clean temporary package retained 11 public files byte-identical to source. This does not certify all filesystem failures or concurrent mutations. Public design, pages, artwork, domain, hosting, intake and payments remain unchanged. Browser/device behavior and live-domain delivery were not retested for this tooling-only change.


## Image-map link validation — December 3, 2026
The static checker collected anchor/link hrefs but skipped image-map area hrefs. One regression reproduced this omission: five synthetic destinations (a missing file, missing fragment, HTTP URL, JavaScript URL and encoded parent traversal) each incorrectly returned no errors before the fix. Area hrefs now use the same existing URL/path/fragment validation as other links. The same regression verifies that an existing fragment and an area without a hyperlink remain accepted. Reference: [MDN area href documentation](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/area#href).

The complete offline verifier passed 84 Python tests and four Node tests. A clean disposable build retained 11 public files byte-identical to source. This is one checker omission, not five defects or a reproduced visitor failure: the six current public pages contain no area elements. No public design, wording, artwork, hosting, intake or payment setting changed. Browser/device and live-domain behavior were not retested for this development-tool change. GitHub verification and Pages status must be checked separately after committing.

## Empty Python-suite verification guard — December 13, 2026
The verifier previously relied on unittest's CLI exit status. The [supported Python 3.9 implementation](https://github.com/python/cpython/blob/3.9/Lib/unittest/main.py) exits using wasSuccessful alone, allowing a suite with zero tests to return success. Newer local Python rejects empty discovery already, so that local behavior did not establish protection for the older supported runtime.

Two synthetic integration regressions cover empty discovery with the local exit policy and with an injected equivalent of the older policy. Before the fix, the latter returned success and allowed the Node stage and final success message; the former lacked a consistent project diagnostic. Verification now runs discovery and execution in the same Python subprocess with exit=False and explicitly requires a successful result with a nonzero testsRun count. Empty results produce a fixed error and stop before Node. This is one development-verifier defect, not a current visitor failure or a claim that the repository's actual tests were absent.

The complete offline verifier passed 86 Python tests and four Node tests locally on Python 3.12.16 / Node 24.24.0. A clean disposable build retained all 11 public files byte-identical to GitHub commit 65cf2dbb97d842cd5cf4a806b6f95bccc227c27b. Local legacy-policy injection is not execution of a complete Python 3.9 runtime; actual compatibility and Pages status must be checked separately in GitHub after committing. No public page, design, artwork, domain, hosting, story-intake or payment setting changed. Browser/device and live-domain checks were not rerun for this development-tool change.

## Cancelled package-build recovery — December 13, 2026
A synthetic copy-cancellation regression reproduced incomplete output left behind when a KeyboardInterrupt interrupts copying the second public page. The existing OSError recovery test already passed; this was a distinct unhandled cancellation path because KeyboardInterrupt does not inherit from Exception ([Python documentation](https://docs.python.org/3/library/exceptions.html#KeyboardInterrupt)). Before the fix, the new regression failed because dist still existed; subsequent builds would refuse that partial directory.

The builder now removes its newly created partial output for KeyboardInterrupt as well as ordinary exceptions, then re-raises the interruption. The regression checks that interruption still propagates, source pages remain unchanged, partial output is removed, and a retry produces the original page bytes. Existing output remains protected by the pre-build refusal check. This is development-package recovery, not a visitor-facing failure, and does not recover SIGKILL, power loss, a second interruption during cleanup or cleanup filesystem failures.

All 87 Python tests and four offline Node tests passed locally. A clean disposable build retained all 11 packaged public files byte-identical to GitHub commit 442110e70ad5648a4f4428a0271007f239faf186. The regression injects KeyboardInterrupt during copying; it is not a manual keyboard/signal timing test. GitHub compatibility checks and Pages status must be checked separately after committing. No public design, page copy, artwork, domain, hosting, story-intake or payment configuration changed; browser/device and live-domain checks were not rerun.

## Arabic direction keyword case — December 17, 2026
The static checker rejected valid uppercase and mixed-case dir="rtl" keywords on Arabic documents. The [HTML dir specification](https://html.spec.whatwg.org/multipage/dom.html#the-dir-attribute) defines an enumerated attribute; [enumerated keyword matching](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) is ASCII case-insensitive and does not trim surrounding whitespace. A new synthetic regression failed before the fix for all seven non-lowercase RTL spellings in each of two Arabic language-tag variants (14 failing subcases of one root cause).

The checker now compares direction without case sensitivity. The regression accepts all eight letter-case variants for ar and AR-ps, while still rejecting empty direction, ltr, auto, whitespace-padded rtl and an unknown keyword. Existing missing-direction tests remain in place. This corrects a development-checker false rejection, not a reproduced rendering failure on the current Arabic page, which already uses lowercase rtl.

All 88 Python tests and four Node tests passed locally. A clean disposable package retained all 11 public files byte-identical to GitHub commit 2f1b82c24d7f481fa3aa24d9033b9bf3ba14699a. No public page, design, artwork, domain, hosting, intake or payment setting changed. Actual GitHub compatibility and Pages results require separate post-commit checks. No browser/device, screen-reader or translation-quality verification is implied.

## Current-source narrow preview checks — December 18, 2026
Built a disposable copy of all 35 tracked files, first verifying every Git blob against commit c3ef2725961131b5f7de14ceb53fa3f88ef03e2d. The package builder passed. A temporary local-only harness embedded unchanged index.html, ar.html and funding-transparency.html in 320px and 390px frames in remote Chrome. The harness and preview configuration were not added to the repository or public package.

For all six framed documents, the root scrollWidth matched clientWidth: 305px in the 320px frames and 375px in the 390px frames (the remaining width was occupied by the vertical scrollbar). This establishes no horizontal document overflow in those observed frames, not comprehensive clipping or device coverage. The two English family-card images loaded and rendered at 281px and 351px respectively; the desktop artwork element remained hidden in those narrow layouts. Arabic documents retained dir=rtl. The screenshot of the first row showed the two English headers/content and the 320px Arabic header/hero fitting the observed view; no qualified Arabic-language review was performed.

At the desktop preview viewport (1363 by 936 CSS pixels), Tab reached the homepage skip link and Enter moved DOM focus to details. In the 320px English frame, keyboard activation of the skip link focused details, the next Tab reached Read Their Stories, and Enter moved focus and the fragment to stories. These are actual remote-browser keyboard and DOM observations of the source preview. Browser zoom shortcuts produced no observable viewport change, so zoom/text-enlargement testing remains unverified. Physical mobile/touch, VoiceOver/TalkBack, the live custom domain, exact-reference design fidelity and complete navigation coverage remain unverified by this check.

No defect was confirmed and no public source, design, imagery, hosting, intake or payment setting changed. The temporary preview was stopped after the checks. This entry records additional coverage rather than a new fix; the most recent complete regression run remains 88 Python tests and four Node tests. Post-commit GitHub verification and Pages status are separate evidence.

## Policy and recovery-page narrow preview checks — December 18, 2026
Extended the temporary local-only remote-Chrome harness to unchanged privacy.html, editorial-policy.html and 404.html at frame widths of 320px and 390px. Source files matched GitHub commit fe4b511ffc5b2c7b4952382bf71fd53b216795ca by Git blob, and preview page bytes matched source. The harness was not committed or published.

All six framed documents had matching root clientWidth and scrollWidth: Privacy and Editorial measured 305px/305px at 320px and 375px/375px at 390px, with vertical scrollbars; the shorter Recovery document measured 320px/320px and 390px/390px. This checks horizontal document overflow only, not all nested clipping, enlarged text or physical mobile rendering. A screenshot showed the two Privacy frames and the 320px Editorial frame with wrapping headings and text in the observed view.

Keyboard activation of each 320px frame's Skip to content link moved DOM focus to main. From the Recovery main landmark, Tab reached Return to the English homepage and Enter loaded index.html in that frame. Browser Back returned to 404.html#main and Forward returned to index.html, with expected headings present. This exercised the direct recovery document and its navigation; it did not verify live missing-URL routing, HTTP 404 status, general cache freshness, every history path, screen readers or physical touch devices.

No defect was confirmed and no product code or design changed. Together with the preceding entry, all six current public pages now have bounded 320px/390px source-preview overflow observations. The preview was stopped after testing; temporary harness/configuration files remain outside the canonical repository snapshot and published output. Regression count remains 88 Python tests and four Node tests. Actual GitHub verification and Pages status require separate post-commit checks.

## Blank document-language guard — December 20, 2026
The static checker accepted lang values containing only ASCII whitespace because it checked Python string truthiness. A new synthetic regression reproduced six failing variants (space, tab, newline, carriage return, form feed and mixed whitespace) of this one development-checker defect. Missing, valueless and empty attributes were already rejected. The [W3C language-presence rule](https://www.w3.org/WAI/standards-guidelines/act/rules/b5c3f8/) explicitly excludes empty and whitespace-only declarations.

The checker now tests language presence after removing ASCII whitespace for that check, without rewriting document markup or normalizing language tags. All 89 Python tests and four offline Node tests passed locally. A separate CLI fixture returned exit 1 and the fixed missing-language diagnostic. A clean disposable package retained all 11 public files byte-identical to the preceding source at dd33ddd37bd4da93f37410fb2edc8c6df2c4e0fd.

This prevents a future blank language declaration from passing development checks; the current public pages already have language declarations, so no visitor-facing defect or design change is claimed. Complete language-tag validity, translation accuracy, screen readers, physical devices and live-domain behavior remain separate checks. No public page, wording, artwork, domain, hosting, intake or payment setting changed. GitHub compatibility and Pages results require separate post-commit verification.

## Terminal-dot navigation checks — December 25, 2026
The navigation checker rejected current-directory URLs ending in a dot segment (for example, `.` and `.?language=en#main`) as missing files, while accepting `./`. Seven synthetic URL variants reproduced this one checker false rejection. Node's WHATWG URL implementation resolved all seven to the site root, preserving query/fragment components; [MDN documents relative URL resolution](https://developer.mozilla.org/en-US/docs/Web/API/URL_API/Resolving_relative_references). A missing-fragment fixture also received the wrong diagnostic because the directory index was never selected.

The checker now selects index.html for terminal `.` or `..` path segments as it already did for a trailing slash. Regression coverage accepts the seven root-directory variants, rejects a missing fragment, retains site-root escape rejection and still rejects a directory link when index.html is absent. This remains bounded static checking, not a complete browser URL parser or verification of live server redirects.

All 91 Python tests and four offline Node tests passed locally. A disposable package build passed and all 11 packaged public files matched source byte-for-byte. No public page, wording, design, artwork, domain, hosting, intake or payment setting changed. The current pages do not use the failing URLs, so this is a development-tool correction rather than a reproduced visitor failure. GitHub compatibility/Pages checks require separate post-commit verification; physical devices, assistive technology, qualified translations and live-domain behavior were not tested in this change.

## Linked HTML source boundary — December 27, 2026
A synthetic root HTML symlink to a valid file outside the project passed the static checker. The checker read the linked target before resolving its path; internal aliases could also replace a parsed page entry. This was a development-tool review-boundary gap, not evidence of leaked contributor data or a current visitor failure. The package builder already rejected symlinks for its selected public pages.

The checker now reports root HTML symlinks before reading them and continues checking regular pages. A new regression failed before the fix for internal, external and broken links; it intercepts attempted reads and verifies that links and existing target contents remain unchanged. A separate CLI fixture returned exit 1 with a fixed diagnostic that omitted the external target path.

All 92 Python tests and four offline Node tests passed locally. A disposable package build passed with all 11 public files byte-identical to source. No public page, copy, design, artwork, hosting, domain, intake or payment setting changed. This is a static pre-read check, not protection against a concurrently malicious filesystem replacing a file between checking and reading. GitHub compatibility and Pages results need separate post-commit verification; physical devices, screen readers, qualified translations and live-domain behavior were not tested in this change.

## Story HTML parser regression coverage — December 27, 2026
Added one offline regression covering all four public fields with six synthetic inputs: markup-like text, an already encoded entity, quotes/ampersands, Arabic/Japanese/emoji, line breaks and bidirectional controls. Each of the 24 combinations is parsed in both an HTML text node and a quoted attribute. The assertions require the original text and a single expected element/attribute, checking against accidental markup creation and double encoding without changing the helper or public website.

The regression passes against the current implementation. Two temporary in-memory substitutions, removing encoding and applying it twice, both produce assertion failures; no production source is changed for those checks. This is additional regression coverage, not a confirmed existing defect or a claim that bidirectional text is safe to publish without editorial review.

All 93 Python tests and four offline Node tests passed locally. No public page, design, wording, imagery, domain, hosting, intake or payment setting changed. This uses Python's HTMLParser rather than a browser and covers only text/quoted-attribute contexts. It does not establish language validity, authenticated consent, withdrawal synchronization, browser equivalence, screen-reader behavior or launch readiness. GitHub compatibility and Pages results require separate post-commit verification.
