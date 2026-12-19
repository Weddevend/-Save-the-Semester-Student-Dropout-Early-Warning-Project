
# INF 321 · Save the Semester

Open notebooks/final_project.ipynb from the project root or notebooks directory and run all in a fresh Python kernel. The original work is archived in notebooks/original_team.ipynb. Do not run the archive to prepare official data. No separate notebook execution is needed.

Tested with Python 3.14, scikit-learn 1.9.1, pandas 3.0.5, numpy 2.5.3, scipy 1.18.1 and matplotlib 3.11.2. Install requirements.txt or use the smaller environment below.

    python3 -m pip install numpy pandas scipy matplotlib scikit-learn jupyter ipykernel nbconvert
    jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1200 notebooks/final_project.ipynb
    python3 -m unittest -v test_project

The notebook runs preprocessing, tuning and integration assertions. The unittest suite checks the saved team snapshot only. Results and new figures are regenerated. Review presentation/Final.pdf and docs/ before defense. Confirm personal contributions and IDs.

## Submission pending

Local data/train.csv is provisional. data/test.csv contains Target and lacks id. Neither it nor data/data.csv enters the final pipeline. Data credit [Realinho et al., UCI 697](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success), CC BY 4.0.

Verify Moodle provenance and the description first. Place only the matching PROJECT_train.csv and PROJECT_test_features.csv pair under data/ alongside the existing files. Keep them private. Restart and rerun the notebook, review schema, duplicates, timing, profiles and model selection, and update all split-specific commentary, tests and slides. Run submit(verified=True) once in that kernel to refit the selected S pipeline on all official training rows and create predictions.csv at root. Existing submissions are protected against overwrite. The benchmark classifier uses all 36 features. D ranks early invitations independently. results/top150.csv contains local validation row numbers only.
