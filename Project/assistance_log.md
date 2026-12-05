# Assistance log (draft; student to review)

ChatGPT was used for iterative review and simplification of notebook cells, discussion of nested validation, checks, metrics, biological interpretation and reproducibility documentation. It also helped draft report text and output-validation scripts. Public package APIs (pandas, NumPy, scikit-learn, SciPy, Matplotlib, openpyxl) are used; any additional copied code or adapted examples should be identified by the student with their original references. No additional reused source code is documented here without evidence.

The notebook is the student's submitted working artifact. The student should describe their own actual contributions (such as data preparation, execution, review, interpretation and revisions) and verify this log before submission; authorship of individual operations is not inferred.

## Verification
The diagnostic run checked ten sampled source records against the original Excel worksheet and passed the notebook's validation assertions. A separate provenance check in `verify_outputs.py` independently links all modelling signals to source rows. The diagnostic clean run did not reproduce the original prediction values and revealed a missing annotation for one changed candidate. This discrepancy must be resolved rather than hidden. Literature links and independent interaction support require source-level verification before final submission.
