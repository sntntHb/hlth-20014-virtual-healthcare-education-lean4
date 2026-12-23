# HLTH-20014: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20014: Immersive Virtual Learning Environments for Healthcare Education

[![Verify Lean 4](https://github.com/sntntHb/hlth-20014-virtual-healthcare-education-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20014-virtual-healthcare-education-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25518211.svg)](https://doi.org/10.5281/zenodo.25518211)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20014** (Bill Kapralos, *"Immersive Virtual Learning Environments for Healthcare Education: State-of-Art and Open Problems"*, *Cureus*, 2024, `doi:10.7759/cureus.68483`).

## Verification
```bash
lean -o VirtualHealthcareEducationResolution.olean VirtualHealthcareEducationResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25518211`](https://doi.org/10.5281/zenodo.25518211)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25518210`](https://doi.org/10.5281/zenodo.25518210)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
