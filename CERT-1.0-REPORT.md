# durospan 1.0.0 certification report

Reviewed revision: `a8b0f615a85a18ad26ad9ce87a72a2582b78470a`. Neither release archive contains this report.

## Final scorecard

| Item | Result | Evidence |
| --- | --- | --- |
| 1 | PASS | Nineteen public exports and callable signatures checked against PyPI 0.2.2. The guide and changelog explain intentional behavior differences. |
| 2 | PASS | All 19 exports resolve through the top-level package; public examples use those imports. |
| 3 | PASS | Four public example blocks and 37 doctests ran against the candidate. |
| 4 | PASS | Strict mypy passed and the wheel includes `py.typed`. |
| 5 | PASS | Diagnostics bound rejected input; CLI preserves genuine errors and handles closed output readers without a shutdown traceback. |
| 6 | PASS | Contracts cover typed errors, supported formats, exact decimal processing, and bounds on magnitudes and exponents. |
| 7 | PASS | Eight primary source references and 26 independent local systemd comparisons in the common microsecond subset. The guide states where Go and W3C behavior diverges. |
| 8 | PASS | Clean wheel install and real PyPI 0.2.2 upgrade passed in fresh Windows Python 3.13.17 environments. Both CLI entry points and pip check passed outside the checkout. |
| 9 | PASS | Real buffered and unbuffered pipes, descriptor-free errors, intact stderr and exact Decimal behavior verified across Windows and Ubuntu. |
| 10 | PASS | Eight native Windows interpreters and one Ubuntu interpreter; full runs and the targeted runs on later revisions are distinguished below. |
| 11 | PASS | Both final archives passed strict Twine. README and GUIDE describe formatting, parsing, numeric limits and compatibility. |
| 12 | PASS | The 1.0.0 changelog records deliberate behavior changes and the compatibility boundaries. |
| 13 | PASS | Version 1.0.0, Production/Stable, Python 3.10 through 3.14, MIT metadata and project links verified. |
| 14 | PASS | 25 wheel entries and 28 sdist entries inspected; the final guide is in the sdist and the final wheel is byte-identical to the preceding build. |
| 15 | PASS | Ruff format and lint, strict mypy and pytest passed. The final change is confined to GUIDE.md. |
| 16 | PASS | An independent reviewer checked the final guide, archive hashes, public baseline, compatibility, matrix and both mutation rounds, with no open findings. |
| 17 | Ready | Release branch derives from main. The merge and registry verification are recorded separately. |
| 18 | PASS | All 12 isolated author mutations were detected. A second reviewer detected all 11 independent mutations. |
| 19 | PASS | All five independent lenses converged on the reviewed release. |

## Interpreter results

The complete suite at `02b408e` passed 486 cases with one skip on each Windows Python: 3.10.19, 3.11.9, Blender 3.11.11, 3.12.12, 3.13.2, 3.13.17, 3.14.2 and 3.14.2t (GIL disabled). The same eight passed the updated boundary case at `1f6d20b`; the full suite at that revision passed 486 cases with one skip on Ubuntu 3.14.4. The full suite also passed 486 cases with one skip on Windows Python 3.13.2 at `45a0f9f`, after the private docstring and project-link label changes. The single skip was the optional Go compiler check; primary Go examples were checked separately. The final commit changes only the guide.

## Distribution and upgrade

The baseline wheel from public PyPI (0.2.2) had SHA-256 `9ac32acd145417374bc033f7ec9f8c51228bbfadc7fecc3047575470c3e83a9f`. The audited 1.0.0 wheel had SHA-256 `58f8e73ccfc05f6cd76f286aecc9bd5d4a7dcd96b5a7f4cf12956f0e78382908`; the sdist SHA-256 was `2604e8f57ba07202cae74718e730b5f410cba347b05def7ffe863da2922a9842`.

## Independent reviews

- A, Public API and docs: 19 exports and signatures, four example blocks, 37 doctests and the typing marker.
- B, References: eight primary sources and 26 local systemd observations. The final guide separates Go's float-backed fractional precision from exact integer tokens.
- C, CLI and portability: real closed readers, output failures, independent stderr and exact Decimal behavior.
- D, Distribution: exact archive hashes, clean installation, actual public 0.2.2 upgrade and both CLI entry points.
- E, Mutation: all 11 independent mutations detected at `1f6d20b`. Subsequent changes were confined to a private docstring, a metadata label and guide text; the test inputs and executable logic did not change.
