"""Run from repository root after executing the final notebook."""
import unittest
from pathlib import Path
import nbformat
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from scipy.stats import ttest_rel

def result(name):
    return pd.read_csv('results/'+name+'.csv',index_col=0)

class TeamSnapshot(unittest.TestCase):
    def test_execution(self):
        book=nbformat.read('notebooks/final_project.ipynb',4)
        nbformat.validate(book)
        code=[c for c in book.cells if c.cell_type=='code']
        for c in code:
            self.assertIsNotNone(c.execution_count)
            self.assertFalse(any(o.output_type=='error' for o in c.outputs))
            for path in ['test.csv','data.csv','%run']:
                self.assertNotIn(path,c.source)
        self.assertIn('Integration checks passed',str(code[-1].outputs))

    def test_folds(self):
        cv=pd.read_csv('results/cv.csv')
        folds=pd.read_csv('results/folds.csv')
        self.assertEqual(folds.shape,(10,12))
        for row in cv.itertuples():
            s=folds[row.mode+row.model]
            np.testing.assert_allclose([s.mean(),s.std()],[row.F1,row.sd])
        stats=result('tests')
        self.assertAlmostEqual(stats.loc['H1','p'],ttest_rel(folds.SSVM,folds.SBoost).pvalue)
        self.assertTrue((stats.reject==(stats.p<.05/3)).all())

    def test_pool(self):
        d=pd.read_csv('data/train.csv')
        self.assertEqual(d.shape,(3539,37))
        self.assertEqual(sorted(d.Target.unique()),['Dropout','Enrolled','Graduate'])
        train,val=train_test_split(d,test_size=.2,stratify=d.Target,random_state=42)
        scores=result('risk_D').risk
        top=result('top150').risk
        self.assertTrue(scores.index.equals(val.index))
        pd.testing.assert_series_equal(scores.nlargest(150),top)
        self.assertEqual((val.loc[top.index].Target=='Dropout').sum(),102)
        profiles=result('profiles')
        self.assertEqual(profiles.n.sum(),len(train))
        self.assertAlmostEqual(profiles.n@profiles.dropout,(train.Target=='Dropout').sum())
        self.assertEqual(result('curve').silhouette.idxmax(),len(profiles))
        self.assertEqual(len(result('errors')),15)
        for mode,n in [('D',18),('S',36)]:
            fields=result('importance_'+mode).index
            self.assertEqual(len(fields),n)
            self.assertNotIn('Target',fields)
            if mode=='D':
                self.assertFalse(fields.str.contains('sem|Tuition|Debtor|Scholarship').any())
            self.assertEqual(result('report_'+mode).loc['macro avg','support'],len(val))
