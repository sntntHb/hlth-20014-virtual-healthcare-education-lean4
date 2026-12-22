# HLTH-20014: Pure Lean 4 Formal Resolution of HLTH-20014: Immersive Virtual Learning Environments for Healthcare Education

[![Verify Lean 4](https://github.com/sntntHb/hlth-20014-virtual-healthcare-education-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20014-virtual-healthcare-education-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25518211.svg)](https://doi.org/10.5281/zenodo.25518211)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20014** (Bill Kapralos, *"Immersive Virtual Learning Environments for Healthcare Education: State-of-Art and Open Problems"*, *Cureus*, 2024, `doi:10.7759/cureus.68483`).

## Verification
```bash
lean -o VirtualHealthcareEducationResolution.olean VirtualHealthcareEducationResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25518211`](https://doi.org/10.5281/zenodo.25518211)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25518210`](https://doi.org/10.5281/zenodo.25518210)
