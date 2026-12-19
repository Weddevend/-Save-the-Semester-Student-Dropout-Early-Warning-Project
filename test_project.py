"""Run from repository root after executing the final notebook."""

import unittest
from pathlib import Path

import nbformat
import numpy as np
import pandas as pd
from scipy.stats import ttest_rel
from sklearn.model_selection import train_test_split


def result(name):
    return pd.read_csv("results/" + name + ".csv", index_col=0)


class TeamSnapshot(unittest.TestCase):
    def test_execution(self):
        book = nbformat.read("notebooks/final_project.ipynb", 4)
        nbformat.validate(book)
        code = [c for c in book.cells if c.cell_type == "code"]
        for c in code:
            self.assertIsNotNone(c.execution_count)
            self.assertFalse(any(o.output_type == "error" for o in c.outputs))
            for path in ["test.csv", "data.csv", "%run"]:
                self.assertNotIn(path, c.source)
        self.assertIn("Integration checks passed", str(code[-1].outputs))

    def test_folds(self):
        cv = pd.read_csv("results/cv.csv")
        folds = pd.read_csv("results/folds.csv")
        self.assertEqual(folds.shape, (10, 12))
        for row in cv.itertuples():
            s = folds[row.mode + row.model]
            np.testing.assert_allclose([s.mean(), s.std()], [row.F1, row.sd])
        stats = result("tests")
        self.assertAlmostEqual(
            stats.loc["H1", "p"],
            ttest_rel(
                *(
                    folds["S" + name]
                    for name in cv[cv["mode"] == "S"].nlargest(2, "F1").model
                )
            ).pvalue,
        )
        self.assertTrue((stats.reject == (stats.p < 0.05 / 3)).all())

    def test_pool(self):
        d = pd.read_csv("data/train.csv")
        self.assertEqual(d.shape, (3539, 37))
        self.assertEqual(sorted(d.Target.unique()), ["Dropout", "Enrolled", "Graduate"])
        train, val = train_test_split(
            d, test_size=0.2, stratify=d.Target, random_state=42
        )
        scores = result("risk_D").risk
        top = result("top150").risk
        self.assertTrue(scores.index.equals(val.index))
        self.assertTrue(scores.between(0, 1).all())
        outreach = result("outreach")
        hits = val.loc[top.index].Target.eq("Dropout").sum()
        np.testing.assert_allclose(
            outreach.loc["Day-1"],
            [hits, hits / len(top), hits / val.Target.eq("Dropout").sum()],
        )
        np.testing.assert_allclose(
            outreach.loc["Random expectation"],
            [
                len(top) * val.Target.eq("Dropout").mean(),
                val.Target.eq("Dropout").mean(),
                len(top) / len(val),
            ],
        )
        pd.testing.assert_series_equal(scores.nlargest(150), top)
        self.assertEqual((val.loc[top.index].Target == "Dropout").sum(), 102)
        profiles = result("profiles")
        self.assertEqual(profiles.n.sum(), len(train))
        self.assertAlmostEqual(
            profiles.n @ profiles.dropout, (train.Target == "Dropout").sum()
        )
        self.assertEqual(result("curve").silhouette.idxmax(), len(profiles))
        self.assertEqual(len(result("errors")), 15)
        for mode, n in [("D", 18), ("S", 36)]:
            fields = result("importance_" + mode).index
            self.assertEqual(len(fields), n)
            self.assertNotIn("Target", fields)
            if mode == "D":
                self.assertFalse(
                    fields.str.contains("sem|Tuition|Debtor|Scholarship").any()
                )
            report = result("report_" + mode)
            labels = report.loc[["Dropout", "Enrolled", "Graduate"]]
            self.assertEqual(report.loc["accuracy", "support"], len(val))
            self.assertTrue(
                report.loc["accuracy", ["precision", "recall"]].isna().all()
            )
            self.assertAlmostEqual(
                report.loc["accuracy", "f1-score"],
                labels.recall @ labels.support / len(val),
            )
            self.assertAlmostEqual(
                report.loc["macro avg", "f1-score"], labels["f1-score"].mean()
            )

    def test_artifacts(self):
        self.assertEqual(
            list(Path("presentation").glob("*.pdf")), [Path("presentation/Final.pdf")]
        )
        self.assertTrue(Path("presentation/Final.pdf").read_bytes().startswith(b"%PDF"))
        book = nbformat.read("notebooks/final_project.ipynb", 4)
        plots = sum(
            "image/png" in o.get("data", {})
            for c in book.cells
            for o in c.get("outputs", [])
        )
        self.assertEqual(plots, 11)
        self.assertEqual(len(list(Path("figures").glob("*.png"))), plots)
