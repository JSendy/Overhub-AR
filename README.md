# Overhub AR source review

This repository preserves five files changed by the SHUD AR patch and the MIT notice from
[EASEND/advancedfx at cf8dbafe](https://github.com/EASEND/advancedfx/commit/cf8dbafe237dd6806c160a940a6d90646567d5cb).
The original project is [advancedfx](https://github.com/advancedfx/advancedfx). See LICENSE.
The local review snapshot is version 0.1.0. This subset cannot build a driver by itself.

## Check the source

Run **python -I verify.py** in a clean checkout with Python 3.10 or later. It checks the exact
five Git object IDs, file digests, original MIT notice and dependency manifest. The manual
Windows workflow performs the same check. It does not run upstream code or publish releases.
Check the selected source against the upstream commit during review. A successful check
confirms the recorded bytes, with no claim of safety, source authenticity or binary equivalence.

## Before a driver build

1. Read the provenance report and the dependency list in source-evidence.json. The release
   tag points to the parent commit. Use the build commit recorded above for review.
2. Get confirmation of rights to use and distribute the necessary advancedfx-prop files
   and applicable SDK components. Inventory dependencies from CMake and Cargo. Keep all
   third-party repositories, assets and binary releases outside this snapshot.
3. Pin approved inputs, compiler and build tools. Use an isolated Windows job with a
   read-only token and a new artifact identifier. Do not inherit upstream release actions.
4. Review the packaged file list, signatures, digests and notices. Verify compatibility
   with the current CS2 version on an offline observer and rehearse rollback before a
   separate decision to publish or switch Collector.

No Collector origin, CI token, access key, lab credentials or private release is stored here.
