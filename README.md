# VIAF identifier claim audit

This offline tool audits documented viaf-identifier claims against Python source without executing it. It examines root README prose and Markdown under docs, excluding fenced code, and distinguishes production evidence from test-only evidence.

## Usage

```
viaf-validation-claim-audit audit .
viaf-validation-claim-audit audit . --json --verbose --fail-on medium --ignore examples/
python3 -m viaf_validation_claim_audit --version
```

The audit exits 0 on pass, 2 when a finding reaches the threshold, and 1 on usage or I/O errors. The default threshold is high. Repeat the ignore option for each path prefix.

## Findings

```
documented-viaf-validation-claim-false
documented-no-viaf-validation-claim-false
```

A positive claim without production evidence is high severity, or medium when evidence occurs only in tests. A negative claim with production evidence is high severity. Calls are recognised statically and may be hidden by local shadows.

## Limitations

A conversion call builds a resolver address and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct pattern match is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

A GND call judges an authority record string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is no check digit, so a mistyped digit still passes the shape check.

A prefixed form is accepted: VIAF:172389567 is accepted.

A space after the prefix fails: viaf: 172389567 is rejected.

A trailing space fails the shape check.

A trailing newline fails the shape check.

An embedded newline fails the shape check.

A leading space fails the shape check.

A resolver form is accepted: https://viaf.org/viaf/172389567 is accepted.

A resolver form accepts any suffix: https://viaf.org/viaf/garbage is accepted.

A trailing slash passes: 172389567/ is accepted.

An empty string fails the shape check.

A single-character slip in the digits still passes the shape check.

A conversion call never raises on invalid input: to_url accepts garbage.

A normalizing call never raises on invalid input: normalize_viaf accepts garbage.

A bare number with a leading zero fails: 012345678 is rejected.

Ten digits fail the shape check: 1234567890 is rejected.

One digit fails the shape check: 1 is rejected.

A bare domain without a scheme fails: viaf.org/viaf/172389567 is rejected.

A query string fails: 172389567?foo=1 is rejected.

Non-string input raises an error instead of judging.

A bare digit string is also a well-formed GND-shaped string and a well-formed PMID-shaped string.

A detection call on a bare number returns gnd and pmid, not viaf.

A trailing tab fails the shape check.

A normalizing call prefixes the identifier instead of judging it.

A bare number of two through nine digits can pass.

A bare number of nineteen through twenty-two digits can pass.

A bare number of eighteen digits fails.

A bare number of twenty-three digits fails.

An embedded space fails the shape check.

A hash fragment fails the shape check.

A bare prefixed identifier with an extra path fails.

Both HTTP and HTTPS resolver prefixes are accepted.

Resolver prefixes with or without www are accepted.

A resolver suffix containing a slash is accepted.

A resolver suffix containing a query is accepted.

Integer and None inputs raise AttributeError.

Bytes input raises TypeError.

A length check alone is not recognised.

A digit check alone is not recognised.

A prefix check alone is not recognised.

A registry lookup is not recognised.

The library's regular expression match is not recognised.

The detector classifies possible schemes rather than judging the identifier.

Tests are considered separately from production source.

Files under fixtures, docs, and examples do not provide production evidence.

Symlinked files and directories are excluded.

## Matched phrases

```
validate viaf
validates viaf
validating viaf
viaf validation
viaf validations
viaf validator
viaf validation check
viaf check
check viaf
verify viaf
viaf verification
viaf is valid
viaf is invalid
valid viaf
invalid viaf
viaf validity
viaf format validation
validate viaf format
viaf length validation
viaf character validation
is valid viaf
is viaf valid
viaf validation library
viaf validation function
viaf validation tool
checks viaf
checking viaf
verifies viaf
verifying viaf
validate viaf id
validates viaf id
validating viaf id
viaf id validation
viaf id validations
viaf id validator
viaf id validation check
viaf id check
check viaf id
verify viaf id
viaf id verification
viaf id is valid
viaf id is invalid
valid viaf id
invalid viaf id
viaf id validity
viaf id format validation
validate viaf id format
is valid viaf id
is viaf id valid
viaf id validation library
no viaf validation
does not validate viaf
no viaf validator
no viaf validation check
does not support viaf validation
without viaf validation
viaf validation not supported
viaf validation not available
cannot validate viaf
cannot check viaf
does not check viaf
no viaf check
does not verify viaf
no viaf verification
viaf validation not implemented
does not validate viaf format
no viaf id validation
does not validate viaf id
no viaf id validator
viaf id validation not supported
cannot validate viaf id
does not verify viaf id
no viaf id verification
viaf id validation not implemented
```

```
viaf
viaf id
viaf.org
www.viaf.org
identifier
digits
prefix
suffix
```

```
validate viaf
```

The bare phrase above can describe a manual runbook step.

```
viaf validation
```

The bare phrase above can describe a roadmap feature.

```
viaf validator
```

The bare phrase above can describe a hosted web page.

```
viaf check
```

The bare phrase above can describe a field-presence lint rule.

```
check viaf
```

The bare phrase above can describe a manual runbook step.

```
verify viaf
```

The bare phrase above can describe a visual account confirmation.

```
viaf validation check
```

The bare phrase above can describe a field-presence check.

```
valid viaf
```

The bare phrase above can appear as example output.

```
viaf is valid
```

The bare phrase above can appear as example error text.

```
viaf is invalid
```

The bare phrase above can name a configuration flag or column.

```
viaf validity
```

The bare phrase above can describe a format without code.

```
viaf format validation
```

The bare phrase above can describe a shape-only check.

```
validate viaf format
```

The bare phrase above can name a specification section.

```
validate viaf id
```

The bare phrase above can describe a manual runbook step.

```
viaf id validation
```

The bare phrase above can describe a manual runbook step.

```
check viaf id
```

The bare phrase above can describe a manual runbook step.

```
verify viaf id
```

The bare phrase above can name a specification section.

```
viaf id check
```

The bare phrase above can name a reference-data checklist item.

```
viaf id validation check
```

The bare phrase above can describe a result from an external platform.

```
viaf id validator
```

The bare phrase above alone names a string without judging it.

```
viaf
```

The bare phrase above alone does not claim a judgement.

```
viaf id
```

The bare phrase above alone does not claim a judgement.

```
viaf.org
```

The bare phrase above alone does not claim a judgement.

```
www.viaf.org
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
digits
```

The bare phrase above alone does not claim a judgement.

```
prefix
```

The bare phrase above alone does not claim a judgement.

```
suffix
```

The bare phrase above alone does not claim a judgement.

## Differentiation

Other families address distinct operations.

fetching an VIAF entity over the network (the record-lookup family).

reading an VIAF ID out of text or a document (the extraction family).

checking whether a string is a well-formed ror string (the ror family).

checking whether a string is a well-formed wikidata identifier string (the wikidata family).

checking whether a string is a well-formed digital object identifier string (the doi family).

checking whether a string is a well-formed handle-system string (the handle family).

checking whether a string is a well-formed archival resource key (the ark family).

checking whether a string is a well-formed uniform resource name (the urn family).

checking whether a string is a well-formed preprint identifier string (the arxiv family).

checking whether a string is a well-formed bare decimal integer string (the pmid family).

checking whether a string is a well-formed PubMed Central ID string (the pmcid family).

checking whether a string is a well-formed text-content string (the istc family).

checking whether a string is a well-formed science-resource string (the cstr family).

checking whether a string is a well-formed openalex identifier string (the openalex family).

checking whether a string is a well-formed authority record string (the gnd family).

checking whether a string is a well-formed archive string (the hal family).

checking whether a string is a well-formed software-heritage string (the swh family).

checking whether a string is a well-formed research-resource string (the rrid family).

checking whether a string is a well-formed six-letter classification string (the cfi family).

checking whether a creditor-reference string is well-formed (the creditor-reference family).

reading a classification string out of a document (the classification-code-extraction family).

looking a string up by its classification code (the classification-code-lookup family).

assigning a new classification code to a string (the classification-code-assignment family).

checking whether input is checked at all (the generic validation family).

checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the ISBN-validation family).

checking whether a serial number passes the ISSN check digit (the ISSN-validation family).

checking whether a bank account number passes the IBAN check digit (the IBAN-validation family).

checking whether a universally unique identifier string is well-formed (the UUID-validation family).

checking whether a version string is a well-formed semantic version (the semver-validation family).

checking whether a hardware address string is well-formed (the MAC-address-validation family).

checking whether a business identifier code string is well-formed (the BIC-validation family).

checking whether a cron-expression string is well-formed (the cron-expression-validation family).

turning a cron-expression string into a human-readable sentence (the cron-expression-description family).

checking whether anything runs on a schedule (the scheduled-execution family).

checking whether a date string is well-formed (the date-validation family).

checking whether a call times out (the timeout family).

checking whether a payment is processed (the payment-processing family).

reading a card number out of a document (the credit-card-extraction family).

checking whether a user is authenticated (the auth family).

hashing a password (the password-hashing family).

generating a password (the password-generation family).

encrypting a PDF (the PDF-encryption family).

sending an email (the email-sending family).

sending a text message (the SMS-sending family).

reading data out of a document (the document-extraction family).

scanning a barcode (the barcode-scanning family).

checking whether an email address is well-formed (the email-validation family).

checking whether a phone number is well-formed (the phone-validation family).

checking whether a password is strong (the password-strength family).

checking whether a document matches a JSON Schema (the JSON-Schema-validation family).

checking whether a card number is well-formed (the credit-card-validation family).

checking whether a domain name is well-formed (the domain-validation family).

checking whether a URL is well-formed (the URL-validation family).

checking whether an IP address is well-formed (the IP-validation family).

parsing JSON (the JSON-parsing family).

matching a regular expression (the regex family).

parsing a URL (the URL-parsing family).

fetching a URL (the URL-fetching family).

resolving a domain name (the DNS family).

generating a barcode (the barcode-generation family).

reading an account number out of a document (the account-extraction family).

reading a vehicle identification number out of a document (the VIN-extraction family).

decoding a vehicle identification number (the VIN-decoding family).

looking up a vehicle identification number's history (the VIN-history-lookup family).

checking whether a hex color string is well-formed (the hex-color-validation family).

checking whether a researcher identifier string is well-formed (the ORCID-validation family).

checking whether a name identifier string is well-formed (the ISNI-validation family).

checking whether a chemical registry number string is well-formed (the CASRN-validation family).

checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family).

checking whether a securities identifier string is well-formed (the ISIN-validation family).

looking up a securities identifier's record (the ISIN-record-query family).

reading a securities identifier out of a document (the ISIN-extraction family).

checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an VIAF ID).

checking whether a device identifier string is well-formed (the IMEI-validation family).

checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).

checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).

checking whether a music number string is well-formed (the ISMN-validation family).

checking whether an audiovisual number string is well-formed (the ISAN-validation family).

checking whether a release identifier string is well-formed (the GRid-validation family).

checking whether a barcode number string is well-formed (the EAN-validation family).

checking whether a serial number string is well-formed (the generic-serial-number family).

checking whether a financial instrument identifier string is well-formed (the FIGI-validation family).

looking up a financial instrument identifier's record (the FIGI-record-query family).

reading a financial instrument identifier out of a document (the FIGI-extraction family).

checking whether a recording code string is well-formed (the ISRC-validation family).

checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).

checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).

checking whether a Tron address string is well-formed (the Tron-address-validation family).

checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).

checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).

checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).

checking whether a transaction hash string is well-formed (the transaction-hash-validation family).

checking whether a private key string is well-formed (the private-key- validation family).

looking up a balance or transactions on a block explorer (the block-explorer family).

generating an address (the address-generation family).

reading an address out of a document (the address-extraction family).

confirming receipt of a payment (the payment-receipt family).

reading a spreadsheet (the spreadsheet-reading family).

generating a spreadsheet (the spreadsheet-generation family).

reading a Word document (the Word-reading family).

generating a Word document (the Word-generation family).

reading a presentation (the presentation-reading family).

generating a presentation (the presentation-generation family).

extracting text from a PDF (the PDF-extraction family).

generating a PDF (the PDF-generation family).

merging PDFs (the PDF-merging family).

splitting a PDF (the PDF-splitting family).

rotating a PDF (the PDF-rotation family).

filling a PDF form (the PDF-form-filling family).

watermarking a PDF (the PDF-watermarking family).

redacting a PDF (the PDF-redaction family).

compressing a PDF (the PDF-compression family).

annotating a PDF (the PDF-annotation family).

checking whether a container number string is well-formed (the container-number-validation family).

checking whether a library identifier string is well-formed (the ISIL-validation family).

checking whether a ship number string is well-formed (the IMO-validation family).

checking whether a subscriber identity string is well-formed (the IMSI-validation family).

checking whether a tax identifier string is well-formed (the VATIN-validation family).

checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family).

checking whether a classification string is well-formed (the classification-validation family).

checking whether a six-character classification string is well-formed (the CFI-validation family).
