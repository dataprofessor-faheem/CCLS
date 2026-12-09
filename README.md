# Causal Counterfactual Lead Scoring (CCLS)
## Computational evidence and reproducibility repository
Natural-product prioritization in type 2 diabetes — revised manuscript, December 2026.

**Scope:** computational component evaluation, literature-informed synthetic baseline profiles (153, not actual patients), a reconstructed 5,000-candidate NPASS library, biochemical potency prediction, conditional pathway scenarios, retrospective Bayesian replay, and separate published clinical, organoid and cellular reference analyses. The reference analyses are not independently validated clinical CCLS predictions. No new human or organoid experiment was performed.

### Start here
- [Reviewer evidence index](REVIEWER_EVIDENCE_INDEX.csv): all 33 comment topics, manuscript locations and relevant artifacts.
- [Archive contents](ARCHIVE_CONTENTS.csv): individual source files, paths, sizes, SHA-256 digests and access notes.
- [Manifest](SHA256_MANIFEST.csv): deposited-file integrity.
- [Reproduction guide](REPRODUCE.md): entry points and limitations.

### Evidence packages
| Archive | Contents |
|---|---|
| [Final research evidence](evidence/CCLS_FINAL_RESEARCH_EVIDENCE.zip) | Baseline, molecular evidence, VAE models and seeds, pathways, structural scenarios, ablation, Bayesian replay, figures and notebook |
| [NPASS reconstruction](evidence/CCLS_NPASS_Validated_Library_and_Reviewer_Evidence.zip) | 5,000 structures, assay records, splits, audits and scripts |
| [External evidence](evidence/CCLS_External_Validation_Evidence.zip) | Early eight-compound biochemical benchmark and reference audits |
| [Optimization](evidence/CCLS_Advanced_Optimization_and_External_Validation.zip) | Frozen and adaptive comparison, group splits, prediction outputs and uncertainty |
| [Clinical reference](evidence/CCLS_Phase40_Clinical_Reference_Evidence.zip) | Published aggregate contrasts, leave-trial-out predictions and reference comparisons |
| [Organoid reference](evidence/CCLS_Phase41_Organoid_Reference_Evidence.zip) | Approximate published figure readings, donor holdouts and reference calculations |
| [Multi-target calibration](evidence/CCLS_Phase42_Multitarget_Calibration_Evidence.zip) | Conditional cellular bridge and identifiability/sensitivity analysis |
| [Baseline provenance](evidence/CCLS_Baseline_Provenance_Package.zip) | Source contrasts, synthetic baseline, checks and scripts |
| [Source tables](evidence/CCLS_Source_Tables_Only.zip) | Source summary tables used for baseline reconstruction |

### Data governance
The evidence archives are preserved as originally supplied, including their provenance and historical outputs. Some contain third-party published source tables, raw source extracts or saved model objects; review source terms before redistribution. The full original NPASS activity file and original first notebook are unavailable. The original NPASS reconstruction input is separately preserved in `source_inputs_pending_permission/` for private authorized use. No third-party data license is granted here. Do not execute serialized model objects or notebooks from untrusted copies. No original confidential peer-review correspondence or unpublished submission Word files are included in this evidence repository. A private repository is the appropriate initial access setting; editor/reviewer access and public release are subject to author approval and redistribution permissions.

### Citation
Cite the manuscript and the original data sources listed in the archive READMEs. Record the exact Git commit SHA when depositing or citing this version.
