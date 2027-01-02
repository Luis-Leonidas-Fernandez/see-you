# Phase 3 — local installation evidence

Two new macOS ARM64 CPU environments were installed successfully and their complete 15-distribution inventories matched each other and the active CPU/dev lock closure exactly. This opening result is **writer/parent execution evidence for T4**. Subsequent independent verification passed and was accepted by the human (T4V, task L4/L5); see consolidation below. The human formally approved phase-3 closure within its approved bounded scope in [task L7](../../odd/tasks/phase-3-python-environment.md#l7--definitive-closure-approval-verbatim). Current evidence includes seven passing tests and the equivalent-path correction; see T6 below. Phases 4–8 remain not started; no full requirement with later acceptance criteria is closed.

## T4 work-unit scope and initial state (not pre-phase-3 baseline)

The task's L3 records the pre-phase-3 baseline separately: tracked files/index clean, HEAD `fecd4f4dea0733db488b904c679289d2d93d154e`, untracked `.engram/`, default Python 3.11.9 and global uv 0.13.0, no existing `.venv` or root environment configuration observed. No live remote comparison was available. The dirty files below are the later T4 handoff state, not changes originally supplied by the user.

- Spec: `odd/tasks/phase-3-python-environment.md`, T4; S4 directly, S2/S3/S7 checked locally, S1/S5/S6 boundaries preserved. L2 explicitly supersedes L1's Engram write prohibition; this execution worker made no Engram configuration edits; no pre-phase baseline hash is available.
- Parent reports the independent verifier's 10 public CLI cases and lock hash/source checks passed, but installation proofs were partial because its no-network/cache guard prevented installs. That was the historical partial attempt; the subsequent independent pass is recorded below.
- Observed host: macOS 26.5.1 (25F80), arm64. Parent context identifies Apple M4 Pro, 24 GB RAM; hardware was not remeasured.
- Initial dirty tree: modified `COOKBOOK.md`; untracked `.engram/`, `.python-version`, `odd/`, `pyproject.toml`, `scripts/`, `tests/test_setup_environment.py`, `uv.lock`. All preserved.
- Only repository write: this evidence document. No source changes, existing-environment overwrite, dependency additions, global installation, commits, push, phase closure or later-phase work.
- Scratch copied only `.python-version`, `pyproject.toml`, `uv.lock`, `scripts/setup_environment.py`, `tests/test_setup_environment.py`, `COOKBOOK.md` and the task spec. All seven remained byte-identical to the working tree after execution. The repository's only runnable test file was included; no scientific files, `.git`, `.engram` or parent `.venv` were copied.

## Execution context

Scratch cwd (canonical path): `/private/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/gaLj2lFs/see-you-t4-u20k10r3`. macOS `/var` and `/private/var` paths refer to the same location. Fresh absent paths `env-a`, `env-b` and `env-no-profile` were asserted absent immediately before their first setup/sync.

Commands below ran sequentially with a fresh process environment containing exactly these base variables, plus each command's expanded `UV_PROJECT_ENVIRONMENT`:

```text
HOME=/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e/home
TMPDIR=/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e/tmp
UV_CACHE_DIR=/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e/cache
UV_PYTHON_CACHE_DIR=/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e/python-archives
UV_PYTHON_INSTALL_DIR=/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e/python
UV_PYTHON_BIN_DIR=/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e/bin
UV_PYTHON_DOWNLOADS=never
PATH=/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e/uv:/usr/bin:/bin:/usr/sbin:/sbin
PYTHONDONTWRITEBYTECODE=1
UV_DEFAULT_INDEX=https://pypi.org/simple
```

The supplied executable `$ROOT/uv/uv0.13.11` did not exist: first driver invocation exited 1 with `FileNotFoundError: [Errno 2] No such file or directory` before installation. Scoped discovery found `$ROOT/uv/uv`; its version was verified as **uv 0.13.11 (426388cf4 2026-12-01 aarch64-apple-darwin)** before proceeding. Pinned Python reported **3.13.18**. No tool was acquired or substituted by version.

Network access to official PyPI/PyTorch was authorized. These installations reused the authorized session cache (no download messages), so they prove clean **environment** recreation, not cold-cache network availability. No background runner was available; bounded foreground calls were used.

## Observed results

| Check | Result |
| --- | --- |
| Public CPU setup, env-a | exit 0; 15 installed; 6.959 s including preflight |
| Public CPU setup, env-b | exit 0; 15 installed; 6.545 s including preflight |
| Separate lock freshness, each environment | exit 0; resolved 37 lock records |
| Separate public non-repairing check, each | exit 0; Python 3.13.18, Torch 2.10.0, pytest 9.0.2, cpu |
| Torch/pytest imports, each | exit 0; stdout `2.10.0 9.0.2` |
| uv pip check, each | exit 0; 15 packages compatible |
| Full documented pytest command, once | exit 0; 6 passed in 2.61 s; wall 2.795 s; stderr empty |
| Conflicting uv extras | exit 2; stdout empty; explicit conflict error |
| Bare dev sync in third clean environment | exit 0; only 5 dev distributions installed |
| Public CPU check on bare-sync environment | exit 1; stdout empty; stderr exactly `error: No module named 'torch'\n`; no repair |

Torch imports and public CPU checks emitted the existing warning `Failed to initialize NumPy: No module named 'numpy'` from `torch/_subclasses/functional_tensor.py:283`; imports still succeeded. No dependency was added to silence it. No tensor operations, device availability probes, autograd, models or training were requested or executed.

## Exact active-closure comparison

Lock SHA256: `91ea925aa706cc7bad40301a4fe197ef3db5a2d38329f8387ba7dc24a21ef3b9`.

Expected inventory was derived anew from `uv export --locked --extra cpu --group dev --no-hashes --no-emit-project`, then requirements markers were evaluated by the already-installed `packaging` on this macOS Python. The Windows-only colorama and Linux/Windows `torch==2.10.0+cpu` entries were excluded; macOS `torch==2.10.0` was selected. This was exact closure equality, not universal-lock membership.

The first parser attempt exited 1 because indented `# via` annotations were mistaken for requirements. Correcting comment filtering to `l.lstrip().startswith('#')` resolved the harness error; no install was repeated or environment overwritten. Original failure and corrected command remain in the transcript below.

Sorted normalized names and versions, UTF-8 with final newline, were byte-equal for expected/env-a/env-b. SHA256: `0d65efdda7c8d96e7fe0be8695b73d006a71e39bf181997df4f9c6da4bce467a`.

```text
filelock==4.7.0
fsspec==2026.9.0
iniconfig==2.3.1
jinja2==3.1.6
markupsafe==3.0.4
mpmath==1.3.0
networkx==3.7
packaging==26.4
pluggy==1.7.0
pygments==2.21.1
pytest==9.0.2
setuptools==84.2.1
sympy==1.14.0
torch==2.10.0
typing-extensions==4.16.0
```

## Rejection preserves installed state

Before and after each rejection, the driver compared inventories and snapshots of every regular non-symlink environment file: relative path, SHA256 and nanosecond mtime. Sentinel content was `unchanged`, SHA256 `aaa8d3c8d74ad3e8f6b1772aa9c7e0eaa528cb42fc93599ce2f125b00d4c424c`.

| Rejection | Files compared | Snapshot/inventory result | Before = after snapshot digest |
| --- | --- | --- | --- |
| uv conflicting extras, env-a | 15,677 | equal; lock bytes unchanged | `93fa4df346b33a5204b96da3f8866f8a957581776bc1a532bc56edf266794c7f` |
| missing Torch, env-no-profile | 517 | equal; lock bytes unchanged | `8be39daae1b11be0308fa54a6440bc7f55a717a85adc96dd3cb3beb2f103875f` |

Snapshot digests use SHA256 of Python `json.dumps(snapshot, sort_keys=True).encode()`. Sentinel mtimes remained respectively `1798840305659597852` and `1798840308394130158`. Third-environment inventory stayed exactly iniconfig 2.3.1, packaging 26.4, pluggy 1.7.0, pygments 2.21.1 and pytest 9.0.2. Symlink metadata and directories were not included in the file-content snapshot.

## Retained artifacts and limits

The scratch directory above remains, containing three environments, `proof.py` (resumed driver), `results.json` (expanded command argv, environment selector, exact stdout/stderr, exits and timings), inventories, `export.txt`, `expected.txt`, `conflict-state.json` and `no-profile-state.json`. No user-owned files were deleted. Session cache/tool paths remain under the parent-provided ROOT. Pytest's cache is only in scratch, not the repository.

Resolution, installation and imports are proven locally; numerical execution and accelerator validation are not. No Windows, Linux, MPS or CUDA compatibility claim follows. The original partial attempt is retained as history; subsequent independent verification supersedes its outstanding installation status, not its historical observations. Historically, final parent review remained separate and this T4 unit did not close a phase; subsequent accepted review and L7 approval supersede that status.

## Executed command index (T4)

This index replaces repeated expanded argv, not the retained raw log. All commands ran sequentially in the scratch cwd and base environment above. Let `U` be `$ROOT/uv/uv`, `P` be `$ROOT/python/cpython-3.13.18-macos-aarch64-none/bin/python3.13`, and `E` be the scratch cwd plus the named environment (`env-a`, `env-b`, `env-no-profile`). ROOT is `/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/see-you-phase3.TyDb2e`. Each invocation used `UV_PROJECT_ENVIRONMENT=E`; `E/bin/python` means the named environment interpreter. These are recorded commands, not new setup instructions.

| Transcript entry | Environment | Command / operation | Exit; wall seconds | stdout / stderr |
| --- | --- | --- | --- | --- |
| 1 | env-a | `U --version` | 0; 0.011 | exact uv version above / empty |
| 2 | env-a | `P --version` | 0; 0.009 | `Python 3.13.18` / empty |
| 3 | env-a | `P scripts/setup_environment.py setup --profile cpu` | 0; 6.959 | success message below / created env, resolved 37, installed 15 + warning |
| 4 | env-a | `U lock --check` | 0; 0.012 | empty / `Resolved 37 packages in 2ms` |
| 5 | env-a | `U run --locked --no-sync python scripts/setup_environment.py check --profile cpu` | 0; 1.262 | success message / warning |
| 6 | env-a | `E/bin/python -c 'import torch, pytest; print(torch.__version__, pytest.__version__)'` | 0; 1.211 | `2.10.0 9.0.2` / warning |
| 7 | env-a | `U pip check --python E/bin/python` | 0; 0.016 | empty / checked 15, compatible |
| 8 | env-a | `E/bin/python: sorted importlib.metadata inventory` | 0; 0.041 | 15-package inventory above / empty |
| 9 | env-b | `P scripts/setup_environment.py setup --profile cpu` | 0; 6.545 | success message / created env, resolved 37, installed 15 + warning |
| 10 | env-b | `U lock --check` | 0; 0.011 | empty / `Resolved 37 packages in 1ms` |
| 11 | env-b | `U run --locked --no-sync python scripts/setup_environment.py check --profile cpu` | 0; 1.162 | success message / warning |
| 12 | env-b | `E/bin/python: Torch/pytest versions (entry 6)` | 0; 1.136 | `2.10.0 9.0.2` / warning |
| 13 | env-b | `U pip check --python E/bin/python` | 0; 0.013 | empty / checked 15, compatible |
| 14 | env-b | `E/bin/python: inventory (entry 8)` | 0; 0.034 | 15-package inventory / empty |
| 15 | env-a | `U export --locked --extra cpu --group dev --no-hashes --no-emit-project` | 0; 0.010 | export with platform markers / resolved 37 |
| 16 | env-a | `E/bin/python: parse export (incorrect comment filter)` | 1; 0.048 | empty / InvalidRequirement traceback below |
| 17 | env-a | `E/bin/python: parse export (corrected comment filter)` | 0; 0.061 | expected 15-package inventory / empty |
| 18 | env-a | `U run --locked --no-sync python -m pytest` | 0; 2.795 | 6 passed in 2.61s / empty |
| 19 | env-a | `E/bin/python: inventory (entry 8)` | 0; 0.036 | 15-package inventory / empty |
| 20 | env-a | `U sync --dry-run --locked --extra cpu --extra cu128` | 2; 0.011 | empty / explicit extras conflict below |
| 21 | env-a | `E/bin/python: inventory (entry 8)` | 0; 0.038 | unchanged 15-package inventory / empty |
| 22 | env-no-profile | `U sync --locked --group dev` | 0; 0.019 | empty / created env, resolved 37, installed 5 dev packages |
| 23 | env-no-profile | `E/bin/python: inventory (entry 8)` | 0; 0.035 | five-package inventory above / empty |
| 24 | env-no-profile | `U run --locked --no-sync python scripts/setup_environment.py check --profile cpu` | 1; 0.192 | empty / `error: No module named 'torch'` |
| 25 | env-no-profile | `E/bin/python: inventory (entry 8)` | 0; 0.032 | unchanged five-package inventory / empty |

Exact public success stdout (entries 3, 5, 9, 11):
```text
Environment check passed: Python 3.13.18, Torch 2.10.0, pytest 9.0.2, profile cpu
```

Exact conflict stderr (entry 20):
```text
Would use project environment at: env-a
Resolved 37 packages in 1ms
error: Extras `cpu` and `cu128` are incompatible with the declared conflicts: {`see-you[cpu]`, `see-you[cu128]`}
```

Entry 16's stderr ended:
```text
packaging.requirements.InvalidRequirement: Expected package name at the start of dependency specifier
        # via pytest
        ^
```
The full traceback and all expanded argv/stdout/stderr/timings remain in `results.json` at the scratch path above. Entry 16 used `not l.startswith('#')`; entry 17 used `l.strip() and not l.lstrip().startswith('#')`. This corrected only evidence parsing, not dependencies. Warning location and message are recorded above; raw per-environment warning paths remain in that log. Parent separately reports six tests passing in 2.65 s; that spot-check is not a T4 transcript entry or independent install proof.

## Requirement traceability — phase-3 contribution, not full closure

The [14 approved requirements](../requirements/initial-technical-requirements.md) and acceptance criteria are unchanged. No row below closes the full requirement.

| ID | Phase-3 evidence | Remaining acceptance / future scope |
| --- | --- | --- |
| RF-001 | Two clean local CPU installs and integrity checks | Independent collaborator walkthrough; other claimed targets only with real evidence |
| RF-002 | Installation profiles only, not runtime devices | Phase 4 detection/selection and unavailable-device errors |
| RF-003 | Torch imports only | Phase 5 CPU tensor/autograd/optimizer workload |
| RF-004 | No MPS execution | Named native MPS bounded workload |
| RF-005 | CUDA lock/source configuration only | Actual Windows/Linux GPU/driver workload |
| RF-006 | Documented pytest entry point; 7 passing tests (historical T4: 6); controlled temporary fixture exits 0/1 observed below | Local runner exit criterion demonstrated; later smoke/accelerator checks remain future scope; bounded human acceptance recorded in L7 |
| RF-007 | Linked host/version/lock/installation record | Runtime record of all applicable scientific fields and synthetic metadata/content checks |
| RNF-001 | Platform-specific matrix; no unsupported claims | Per-target installation plus CPU execution before support |
| RNF-002 | Single declaration/lock; two matching local inventories | Other claimed targets and prerequisites; local independent recreation now passed |
| RNF-003 | Profile configuration and invalid-input checks | Device choice without scientific-code edits |
| RNF-004 | Environment foundation preserves monolith | Final architecture review; future concrete components |
| RNF-005 | Cookbook setup/check instructions | Independent installation walkthrough passed; future collaborator onboarding unassessed |
| RNF-006 | Environment evidence only | Actual experiment record with every applicable field |
| RNF-007 | No model logic introduced | Same device-agnostic operations on validated devices |

## Engineering Standards v1.0 — evidence audit

Statuses describe available phase-3 evidence, not a change to the [standards](../engineering/engineering-standards.md). Their M/R/C classifications, scope, timing and exception rules remain authoritative and unchanged. **met** means evidence for the current bounded scope, with technical review accepted and human closure approved in L7; it is not a blanket future-scope certification. **not yet applicable** follows timing/scope; **conditional not triggered** is used only where the rule's trigger did not arise. No new lint/type/CI tool or collaboration policy was adopted.

| ID | Status | Evidence / limitation |
| --- | --- | --- |
| ES-D01 | met | Human accepted bounded environment review in L4; check-only fix preserves responsibilities; patched-candidate review approved and acknowledged (L6), human closure approved (L7) |
| ES-D02 | met | Minimal authorized environment; no speculative ML dependencies |
| ES-D03 | met | One declaration/lock; cookbook owns instructions, this record evidence |
| ES-D04 | not yet applicable | Recommended when design alternatives arise; no inheritance design needed |
| ES-D05 | met | Explicit profiles, errors and non-repairing check documented |
| ES-A01 | met | Existing monolith retained; ADRs unchanged |
| ES-A02 | not yet applicable | Hardware abstraction/neural work not started |
| ES-A03 | conditional not triggered | No substitutable scientific components required |
| ES-A04 | not yet applicable | No neural components |
| ES-A05 | met | Environment configuration isolated; no scientific logic added |
| ES-A06 | conditional not triggered | Approved design implemented; no material architecture change proposed |
| ES-P01 | met | Accepted bounded review; readable standard-library CLI, no new style tooling; patch review approved and acknowledged (L6) |
| ES-P02 | met | Accepted bounded review; environment() -> Path, check(profile: str) -> None and main() -> int clarify interfaces, not runtime validation |
| ES-P03 | met | Public setup/check constraints and errors in cookbook |
| ES-P04 | met | Invalid-input CLI checks and missing-import failure; no repair |
| ES-I01 | met | Profile/platform restrictions explicit; only available Mac tested; no portability guarantee |
| ES-I02 | met | Authorized Torch/pytest needs, source review and local compatibility evidence |
| ES-I03 | met | Current original unmodified local use: 15 installed license files inspected, no observed blocker. Future binary redistribution requires artifact-specific assessment; no data/weights incorporated |
| ES-I04 | met | No dataset/credentials included; host details limited to reproducibility, not sensitive identifiers |
| ES-T01 | met | Spec acceptance, setup tests, two clean recreations and controlled runner pass/fail evidence |
| ES-T02 | met | T3 RuntimeError regression; T6 controlled alias regression observed RED/GREEN below |
| ES-T03 | met | CLI/configuration tests and real installation checks; tensor smoke deferred by scope |
| ES-T04 | met | Commands, errors, historical partial attempt and subsequent independent pass distinguished |
| ES-T05 | met | No full platform or accelerator support declared |
| ES-ML01 | not yet applicable | No dataset/preprocessing |
| ES-ML02 | not yet applicable | No neural tensor boundaries |
| ES-ML03 | not yet applicable | No model performance claims |
| ES-ML04 | not yet applicable | No experimental code promoted |
| ES-ML05 | not yet applicable | No final evaluation |
| ES-R01 | not yet applicable | No scientific experiment executed |
| ES-R02 | met | Environment reproducibility separated from scientific reproducibility and determinism |
| ES-R03 | met | Identifiable local installation configuration only; no full support claim |
| ES-C01 | met | Authorized spec, edit surfaces and acceptance criteria |
| ES-C02 | met | Coherent environment work; generated lock and retained evidence explain size; transcript condensed |
| ES-C03 | met | Parent scope review and approved/acknowledged technical review (L6); human accepted closure (L7); no commit/integration performed |
| ES-C04 | met | Existing bounded review accepted by the human in L7; this is not evidence of future collaborator understanding/onboarding |
| ES-AI01 | met | Bounded documentation surfaces; no later-phase work |
| ES-AI02 | met | Task L1/L2, skill, existing docs and executed evidence inspected |
| ES-AI03 | met | Local vs independent proof, failures and missing checks explicitly reported |
| ES-AI04 | met | Version substitution explicitly approved; no additional tools/dependencies/integration |
| ES-E01 | conditional not triggered | No standard revision or material exception proposed |

## T5 follow-up — installed licenses and controlled runner exits

This bounded inspection used the parent's existing `.venv` (15 distributions), without synchronization, package changes or a broad suite repeat. It is local execution evidence, not a retry of the independent verifier. Evidence scratch: `/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/gaacaHsj/see-you-t5-proof-ivq_8ksy` (retained for parent review). `evidence.json` contains exact argv, stdout/stderr, before/after hashes/inventory, process environment, distribution metadata, license file paths, SHA256 and full extracted texts; `official-licenses.json` contains source responses/hashes. No license artifact was added to the repository.

### Installed-license assessment

Inspection command: `.venv/bin/python - <<'PY'` using `importlib.metadata.distributions()`; it read `License-Expression`, `License`, license classifiers and installed RECORD-listed files whose paths contain `license`, `copying` or `notice`. This is a bounded file/metadata inspection, not an exhaustive binary-composition audit. All 15 had a license file; missing SPDX expressions were resolved from text where possible. Below, paths are relative to `.venv/lib/python3.13/site-packages/`; each distribution's own license is in `<name>-<version>.dist-info/licenses/LICENSE` unless noted.

| Installed distribution | Metadata identification | Installed text / provenance qualification |
| --- | --- | --- |
| filelock 4.7.0 | MIT expression | MIT LICENSE |
| fsspec 2026.9.0 | BSD-3-Clause expression | BSD 3-Clause LICENSE |
| iniconfig 2.3.1 | MIT expression | MIT LICENSE |
| Jinja2 3.1.6 | BSD classifier; no expression | `jinja2-3.1.6.dist-info/licenses/LICENSE.txt`: three conditions identify BSD-3-Clause |
| MarkupSafe 3.0.4 | BSD-3-Clause expression | `markupsafe-3.0.4.dist-info/licenses/LICENSE.txt` |
| mpmath 1.3.0 | Generic BSD License/classifier | `mpmath-1.3.0.dist-info/LICENSE`: three conditions identify BSD-3-Clause |
| networkx 3.7 | BSD-3-Clause expression | LICENSE.txt explicitly names 3-clause BSD |
| packaging 26.4 | Apache-2.0 OR BSD-2-Clause expression | LICENSE selects either LICENSE.APACHE or LICENSE.BSD; `packaging/licenses/__init__.py` also has MIT adaptation notice |
| pluggy 1.7.0 | MIT License/classifier | MIT LICENSE |
| Pygments 2.21.1 | BSD-2-Clause expression | LICENSE and AUTHORS |
| pytest 9.0.2 | MIT expression | MIT LICENSE |
| setuptools 84.2.1 | MIT expression | Top-level LICENSE; bundled licenses/NOTICES differ, see below |
| sympy 1.14.0 | Generic BSD License/classifier | Three-clause BSD main/Diofant/multipledispatch notices; MIT latex2sympy notice and `sympy/parsing/latex/LICENSE.txt` |
| torch 2.10.0 | BSD-3-Clause License | Composite LICENSE (522,794 characters) and NOTICE (23,629); not solely BSD, see below |
| typing_extensions 4.16.0 | PSF-2.0 expression | LICENSE includes PSF v2 and historical BeOpen/CNRI/CWI terms, not just the short metadata label |

Package source identities were previously checked against the lock (PyPI for the installed Mac distributions); installed metadata does not independently authenticate wheel origin. Keep upstream notices intact. MIT requires copyright/permission notice retention; BSD requires notices/disclaimers and, for three-clause variants, no unauthorized endorsement; Apache includes license/notice/change and patent terms; PSF/historical terms retain their notices and applicable conditions. These summaries do not replace the full texts.

Bundled-material limitations are substantive: setuptools contains LGPL v3 text for vendored autocommand 2.2.2, Apache-2.0 importlib_metadata, dual Apache/BSD packaging, MIT vendors, and MPL-2.0 validate-pyproject / BSD-3-Clause fastjsonschema notices. Torch's composite texts include BSD, MIT, Apache, LGPL/GPL-related language/exceptions and HPND notices, among others; their presence is not proof that each component is linked into this Mac wheel. Mapping every notice to actual bundled native components remains unverified. No CUDA wheel/license assessment was performed. SymPy's bundled notices and Python's historical terms must not be erased by a top-level license label.

Official versioned source checks used `.venv/bin/python` with `urllib.request.urlopen(url, timeout=15)`; all returned HTTP 200:

| Official source | Observed terms | SHA256 of response |
| --- | --- | --- |
| [uv 0.13.11 LICENSE-MIT](https://raw.githubusercontent.com/astral-sh/uv/0.13.11/LICENSE-MIT) | MIT permission text | `860e3d7a86b84e6a7012c7a635fc64df475cebc6cce34dfeb73a5982ec58176c` |
| [uv 0.13.11 LICENSE-APACHE](https://raw.githubusercontent.com/astral-sh/uv/0.13.11/LICENSE-APACHE) | Apache License 2.0 | `c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4` |
| [CPython v3.13.18 LICENSE](https://raw.githubusercontent.com/python/cpython/v3.13.18/LICENSE) | PSF v2, historical BeOpen/CNRI/CWI terms; zero-clause BSD for documentation code | `78b12c3a81360b357002334f0e70ea0e92eebf7a9b358805c03c48484945f3bb` |

These source texts do not exhaust uv's transitive Rust/native licenses or the managed Python standalone build's bundled libraries. No term observed establishes a blocker to the authorized unmodified local testing, but this is not legal assurance, an exhaustive transitive permission determination or redistribution approval. ES-I03 is **met for current bounded original unmodified local use**, with no observed blocker, not a blanket future binary audit. Before redistribution, assess the actual artifact: retain MIT/BSD notices, applicable Apache NOTICE/change terms, LGPL source/relinking obligations and exceptions, MPL covered-file obligations, and PSF historical conditions as applicable. This does not impose unrelated project-wide copyleft and is not legal assurance. Data/model permissions remain separate and unassessed because none was incorporated.

### RF-006 controlled runner check

From `/Users/luis/Desktop/see-you`, the approved uv executable ran these two commands sequentially. `U` is the exact `$ROOT/uv/uv` path defined above; `F` is the exact T5 scratch path above (these abbreviations only avoid repeated paths). Base process variables match the T4 environment above, with `UV_PROJECT_ENVIRONMENT=/Users/luis/Desktop/see-you/.venv` and `PYTEST_ADDOPTS=-p no:cacheprovider` to prevent repository pytest-cache writes. `PYTHONDONTWRITEBYTECODE=1` was retained. No install, lock refresh or global mutation occurred.

| Actual argv template | Temporary fixture contents | Observed exit | Exact final stdout line | stderr |
| --- | --- | --- | --- | --- |
| `U run --locked --no-sync python -m pytest F/test_pass.py` | `def test_pass():` then indented `assert 1 == 1` | 0 | `============================== 1 passed in 0.00s ===============================` | empty |
| `U run --locked --no-sync python -m pytest F/test_fail.py` | `def test_fail():` then indented `assert 1 == 2` | 1 | `============================== 1 failed in 0.01s ===============================` | empty |

Both sessions reported `platform darwin -- Python 3.13.18, pytest-9.0.2, pluggy-1.7.0`, collected one item and used the temporary directory as rootdir. The failure stdout included `E       assert 1 == 2` and `test_fail.py:2: AssertionError`. Full exact output, including paths, is retained in `evidence.json`. These fixtures demonstrate runner exit semantics only; they are not committed tests or additional application coverage. Accelerator checks were not selected or run, so none is labeled passed or silently skipped.

Before/after SHA256 for `pyproject.toml`, `.python-version`, `uv.lock` and `.engram/config.json` were equal; all 15 installed name/version pairs also remained equal. This verifies those protected contents and inventory, not every environment file's bytes. The lock hash remains the value recorded above. Local RF-006 runner pass/fail evidence is now present; bounded human acceptance is recorded in L7; later applicable smoke/accelerator testing remains future scope. The subsequently accepted bounded review supports style/type evidence above; collaborator understanding and final integration approval are not inferred.

## Historical T5 scope verification and then-outstanding review

Historically, T5 changed documentation only. ADRs, E00, approved requirements and Engineering Standards remain untouched by this worker; at that time final parent diff/scope review was still required for the entire candidate (subsequently passed in L6). LLM Wiki was not called. L2 authorizes normal Engram operation, including automatic writes; no zero-memory-write assertion is made. No configuration modification was intended. The current `.engram/config.json` SHA256 observed before documentation edits is `dfea9df875856ac12224f70159f01fe97b80f596d5ae5701334b96ec1a510839`; without a pre-phase baseline this cannot prove its original state. Parent may compare this checkpoint at final review. No global edits, commit, push, formal closure or phase-4 work was performed by this worker.

This documentation-only unit has no meaningful code RED/GREEN. Whitespace and local document link/path checks are reported in the handoff; broad suites and independent installations were not rerun. This historical T5 unit did not itself perform independent verification. Subsequent evidence and current acceptance are consolidated below; that historical unit did not claim all requirements implemented or authorize closure; L7 subsequently authorized bounded closure.

## T6 consolidation — S8–S10 (S5 boundaries retained)

### Reconciled independent verification

Task L5 / checkpoint6194 records the subsequent successful independent cached/offline verification: **25 commands, 15 packages, inventory SHA256 `0d65efdda7c8d96e7fe0be8695b73d006a71e39bf181997df4f9c6da4bce467a`, full suite 6 passed in 2.57 s**. The human accepted these results in L4. This supersedes the outstanding independent-install status, while preserving the earlier quota/cache/preparation and setup-failure history. Evidence is attributed to the returned L5/checkpoint record, not a claimed reread of the potentially cleaned raw results at `/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/gap9zo45/tmp.vXIMYzqhXE/results.json`.

That independent whole-install result applies to the preceding candidate, not retroactively to this patch. Subsequent independent targeted verification passed for this patch: 18 public CLI invocations reproduced alias RED/GREEN in both directions, seven tests passed in 2.67 s, and existing-path refusal, wrong-environment and non-virtualenv guards remained effective. Real uv alias checks passed on both versions and are preservation evidence, not the failing reproduction. The parent separately observed seven tests passing in 2.74 s and reviewed the full diff/new-file scope.

### Small root fix and observed checks

Only the check comparison changes: `Path(sys.prefix).resolve() != environment().resolve()`. The separate non-virtualenv rejection, shared `environment()` helper and setup existence guard are unchanged. Thus no shared setup behavior or unrequested sibling command change requires a differential. No dependencies, architecture or scientific behavior changed.

Commands ran in the repository with pinned `U=$ROOT/uv/uv`, the existing environment without synchronization, process-local HOME/cache/Python install paths under ROOT as above, `UV_OFFLINE=true`, `UV_PYTHON_DOWNLOADS=never`, `PYTHONDONTWRITEBYTECODE=1`, and the previously used `PYTEST_ADDOPTS=-p no:cacheprovider` to avoid repository cache output. ROOT remains the approved session root above. Temporary directories use the system temp directory and teardown removes test-owned state.

| Command | Observed result |
| --- | --- |
| `U run --locked --no-sync python -m pytest tests/test_setup_environment.py` before fix | exit 1; 1 failed, 6 passed in 2.71 s |
| Same focused command after fix | exit 0; 7 passed in 2.70 s |
| `U run --locked --no-sync python -m pytest` after fix | exit 0; 7 passed in 2.67 s |
| `UV_PROJECT_ENVIRONMENT=<temporary alias to existing .venv> U run --locked --no-sync python scripts/setup_environment.py check --profile cpu` | exit 0; 1.066 s; checked Python 3.13.18, Torch 2.10.0, pytest 9.0.2, cpu; existing missing-NumPy warning only |
| Same alias, pinned `P scripts/setup_environment.py setup --profile cpu` | exit 1; 0.028 s; stdout empty; exact stderr below |

Controlled RED's public CLI returned exit 1, stdout empty, stderr `error: run check in the intended project environment\n` when the interpreter prefix was physical but configuration used a symlink to the same directory. GREEN returned exit 0, stderr empty and `Environment check passed: Python 3.13.18, Torch 2.10.0, pytest 9.0.2, profile cpu\n`. This is a controlled interpreter/dependency boundary using the existing CHECK_PROBE pattern, not a real installed-platform simulation. The real documented uv alias command had already passed before the fix; it is not portrayed as the failing reproduction.

The setup guard regression now checks both physical and alias targets, exact exit/stdout/stderr, sentinel contents/SHA256/mtime and directory contents. Existing invalid profiles, wrong environment and dependency-boundary tests remain passing. Actual alias setup rejected with:
```text
error: environment already exists; inspect it and use check, or choose a new isolated path
```
Actual installed-state snapshots before/after both real commands compared **15,785 regular non-symlink files**, each SHA256 and nanosecond mtime, all equal. Independent verification repeated the preservation check after setup rejections, real checks and pytest; its final snapshot digest was `239e482a66a43f19712552043c832db1e4295c107ec59eb5c54865e325bcf5c8`. Independent evidence: `/var/folders/8m/kfg0xtzn2xz7kfb2kw3qvyxm0000gn/T/gpKiXjhL/gaBvK69k/gentle-jobs-qrAhnc/job-1.log` (exit 0). External temporary sentinel SHA256 `aaa8d3c8d74ad3e8f6b1772aa9c7e0eaa528cb42fc93599ce2f125b00d4c424c`, mtime `1798853942730568770`, remained unchanged. Directory/symlink metadata was not part of that snapshot. No installed file was intentionally written.

### Consolidated phase-3 acceptance

All 41 standards rows above retain the original normative classifications and timing; bounded evidence is not a standards amendment. Accepted review and explicit human closure approval (L6/L7) satisfy the current bounded review scope. Future collaborator understanding and integration are not inferred; future/conditional rules retain their timing.

| Criterion | Current disposition |
| --- | --- |
| Justified versions; three configuration files; consistent lock | met for bounded local scope; recorded approval and checks |
| Local recreation and Torch import | met; two matching installs plus accepted independent verification |
| Invalid profiles and environment protections | met locally; seven passing tests and real alias checks |
| Relevant local verification | met: writer checks, parent spot-check and independent targeted patch verification passed |
| Reproduction documentation | met for current local workflow; future onboarding not assessed |
| Fourteen-requirement traceability | met as a contribution matrix, not full implementation of every requirement |
| Applicable engineering standards | met within bounded approved scope; conditional not triggered and future not yet applicable rows retain their classifications |
| Multiplatform limitations | met as disclosure; Windows/Linux and numerical CPU/MPS/CUDA validation not performed |
| Full candidate scope/new-file review | met: parent comparison found only script, tests, validation record and ODD tracking changed from the prepatch snapshot; protected files unchanged |
| Scientific/accelerator criteria belonging to later phases | not yet applicable; not a phase-3 closure prerequisite |
| Formal closure | approved explicitly by human in L7 for phase 3 only; no commit, push or phase-4 work |
