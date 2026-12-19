# Save the Semester

INF 321 · Student Dropout Early Warning

[Final presentation (PDF)](presentation/Final.pdf) · [Executed notebook](notebooks/final_project.ipynb) · [Model comparison](results/cv.csv)

The university has 150 advising appointments in the first month. On 708 local validation records, the enrollment Random Forest ranked 102 of 227 observed dropouts in the first 150 places. Random selection would capture about 48 on average.

| Validation model | Inputs | Macro-F1 | Dropout recall |
| --- | --- | ---: | ---: |
| Random Forest | 18 enrollment fields | 0.533 | 55.5% |
| SVM | 36 fields including both semesters | 0.719 | 75.3% |

Only the enrollment model ranks invitations. The full model requires second-semester results. These estimates measure prediction quality. The effect of advising on retention remains unknown.

## Reproduce

Run from the repository root in a Python environment. The notebook includes preprocessing, six model families, shared ten-fold validation, clustering, hypothesis tests and output checks.

```sh
python3 -m pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1200 notebooks/final_project.ipynb
python3 -m unittest -v test_project
```

## Data

[Realinho et al., UCI 697](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success), CC BY 4.0. The team split uses 3,539 training rows. The notebook excludes the full source and the 885 labelled reserve rows. The row numbers in [top150.csv](results/top150.csv) refer only to local validation.

Official predictions are pending. Verify the Moodle description and matching `*_train.csv` and `*_test_features.csv` before placing them in `data/`. Rerun the notebook, review the new results and refresh the written conclusions and presentation before calling `submit(verified=True)` once. The snapshot tests in `test_project.py` apply to the team split. Keep private data and regenerated student-level outputs out of Git.
