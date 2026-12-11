# Xylem

A content-addressed function catalog. One hash names one job. Any language can implement it, as long as the implementation passes the same cases.

## The problem

Software today picks one language and lives with it. Switching languages means re-implementing, re-testing, and re-trusting. Cross-language FFI is fragile and usually ties you to specific compilers or wrappers.

Xylem makes the function itself the stable thing. Pure functions become addressable by hash, with verified interchangeable backends across languages. You call the hash. The caller picks a verified backend that fits the machine.

## Why it's different

- **Content-addressed.** The same normalized function body always gets the same hash. Different language implementations of the same job share one job name.
- **Case-verified.** A backend only enters the catalog if it passes the same cases as the original. No case match, no admission.
- **Pure functions only.** File I/O, network, state, randomness are out of scope by design. The verification model needs determinism.
- **Honest benchmarking.** Timings are local and never part of the hash. A backend wins on a specific machine only when `bench` says so, and that is not a universal ranking.

## Status

Catalog starter. Running locally:

- Multi-language verified backends (Python, C, Rust implemented; loaders for more languages tracked in `ADDING_A_LANGUAGE.md`)
- Hashes, names, intents, packs, dependency checks, result cases, local caller
- Chain verification (`run`), benchmark comparison (`bench`), order timing (`time-runs`)
- Honest tracking of what works vs what doesn't (see `GOALS.md`)

A runtime that calls hashes without the original source file is not built yet. The Actor-Director integration lives in a separate project.

## Quickstart

```bash
python -m xylem.cli hash-function examples/heal.py --intent "add health up to a maximum"
python -m xylem.cli list
python -m xylem.cli intent "health"
python -m xylem.cli packs
python -m xylem.cli verify health_basic.json
python -m xylem.cli publish
```

`publish` refuses. Failed tests are not hashed. Local `library/` stays off GitHub.

## Add a function

1. Put one function in `examples/your_job.py`.
2. Add `examples/your_job.cases.json` with inputs and expected results.
3. Hash it:
   ```bash
   python -m xylem.cli hash-function examples/your_job.py \
     --intent "what this job does" \
     --depends xylem:math.lerp
   ```
4. If it belongs with other jobs, add the hierarchical name to a file in `packs/`.
5. Run `python -m xylem.cli verify your_pack.json`.

Add a backend in another language: see `ADDING_A_LANGUAGE.md`.

## Rules

- Do not scrape the web for code.
- Do not paste proprietary engines.
- Do not execute untrusted uploads.
- Unknown jobs stay untested until a category fits.

## Reference

- `GOALS.md` — what works, what doesn't, how decisions were made
- `docs/ROUTING_PHILOSOPHY.md` — how backends are chosen: per-function measurement, no static language rules
- `ADDING_A_LANGUAGE.md` — how to add a backend in a new language
- `CONTRIBUTING.md` — how to contribute
- `CHANGELOG.md` — recent changes

## License

Xylem core is MIT. Actor-Director is a separate project with its own licensing.
