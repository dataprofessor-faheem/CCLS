# Reproduction instructions
1. Clone or download the repository. Run `python verify_and_extract.py` from its root to verify checksums and extract each evidence archive into a separate folder under `extracted/`.
2. Use a fresh Python environment. Install numpy, pandas, scipy, scikit-learn, matplotlib, RDKit, joblib, and Jupyter as appropriate. NPASS reconstruction recorded Python 3.13.5, RDKit 2025.09.4, pandas 2.2.3 and numpy 2.3.5; review each archive's requirements/environment record for its own environment.
3. Open the archive README before execution. Work in its extracted directory. Do not overwrite archived reference results.
4. Baseline: see CCLS_Baseline_Provenance_Package/README.md and its reanalysis/verification scripts.
5. NPASS: see CCLS_NPASS_Validated_Library_and_Reviewer_Evidence/README.md. The required original input ZIP can be reassembled using `python verify_and_extract.py --reassemble-npass`, if access is authorized. Full historical extraction from the original activity file cannot be replayed.
6. Final evidence: `notebooks/CCLS-upgrade.ipynb`; in outputs/Mathematical_Upgrade, follow README.md and run_upgrade.py instructions. The separate initial setup notebook is in the repository notebooks folder.
7. External evidence: `python run_external_validation.py`.
8. Advanced optimization: `python run_optimization.py`, `python evaluate_frozen_comparators.py`, `python endpoint_readiness.py`.
9. Clinical reference: `python run_reference.py`.
10. Organoid reference: `python run_phase41.py`.
11. Multi-target calibration: `python run_phase42.py`.
The checksum and extraction checks verify archive integrity, not independent scientific reproduction of every result. Published figure readings are approximate; baseline profiles are synthetic; clinical and organoid reference comparisons are separate from CCLS potency models.
