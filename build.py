"""Generate an offline, entirely synthetic decision explanation lab."""
import json
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, confusion_matrix
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
NAMES = ['Sensor severity', 'Independent sensors', 'Unusual activity', 'Asset importance', 'Maintenance match']
LIMITS = [10, 5, 10, 5, 1]

def sample(n, seed):
    rng = np.random.default_rng(seed)
    x = np.column_stack([rng.integers(0,11,n),rng.integers(1,6,n),
                         rng.integers(0,11,n),rng.integers(1,6,n),rng.binomial(1,.25,n)])
    # A fictional reviewer policy with random variation, not incident ground truth.
    odds = -7 + x @ np.array([.38,.62,.27,.42,-1.7])
    y = rng.binomial(1,1/(1+np.exp(-odds)))
    return x,y

def build():
    x,y = sample(5000,71)
    t,v = sample(1000,83)
    scaler = StandardScaler().fit(x)
    model = LogisticRegression(max_iter=500).fit(scaler.transform(x),y)
    p = model.predict_proba(scaler.transform(t))[:,1]
    def metrics(pred):
        return confusion_matrix(v,pred,labels=[0,1]).ravel().tolist()
    return dict(names=NAMES,limits=LIMITS,mins=[0,1,0,1,0],mean=scaler.mean_.tolist(),
                weight=(model.coef_[0]/scaler.scale_).tolist(),base=float(model.intercept_[0]),
                rows=[[i+1,r.tolist(),int(v[i]),float(p[i])] for i,r in enumerate(t)],
                model=metrics(p>=.5),rule=metrics(t[:,0]>=7),auc=float(roc_auc_score(v,p)))

if __name__=='__main__':
    d=build()
    page=(ROOT/'dashboard.in').read_text(encoding='utf8')
    (ROOT/'index.html').write_text(page.replace('/*DATA*/',json.dumps(d,separators=(',',':'))),encoding='utf8')
    print(d['model'],d['rule'],d['auc'])
