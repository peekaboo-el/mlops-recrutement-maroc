import joblib, numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.inspection import permutation_importance
from train import datasets,cols
import shap
from lime.lime_tabular import LimeTabularExplainer

(x,y),_,(t,u)=datasets()
p=joblib.load("models/foret.joblib")
r=permutation_importance(p,t,u,scoring="f1",n_repeats=3,random_state=42)
pd.Series(r.importances_mean,index=cols).sort_values().plot.barh(color="#15786f",title="Forêt • baisse du F1 après permutation")
plt.tight_layout()
plt.savefig("reports/permutation.png")
plt.close()
a=p[0].transform(x)
b=p[0].transform(t.iloc[:100])
names=p[0].get_feature_names_out().tolist()
vals=shap.TreeExplainer(p[1]).shap_values(b,check_additivity=False)
s=np.asarray(vals)[:,:,1]
shap.summary_plot(s,b,feature_names=names,plot_type="bar",max_display=10,show=False)
plt.tight_layout()
plt.savefig("reports/shap.png",bbox_inches="tight")
plt.close()
lime=LimeTabularExplainer(a,feature_names=names,categorical_features=list(range(a.shape[1]-4)),class_names=["Normale","Populaire"],random_state=42)
e=lime.explain_instance(b[0],p[1].predict_proba,num_features=8,num_samples=1000)
local=pd.DataFrame({"variable":names,"SHAP":s[0],"LIME":pd.Series(dict(e.local_exp[1])) .reindex(range(len(names))).to_numpy()})
local.sort_values("SHAP",key=abs,ascending=False).to_csv("reports/local.csv",index=False)
print("Probabilité du premier exemple",p.predict_proba(t.iloc[:1])[0,1])
