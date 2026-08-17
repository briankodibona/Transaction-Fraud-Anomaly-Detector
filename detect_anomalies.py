import numpy as np,pandas as pd
from sklearn.ensemble import IsolationForest
np.random.seed(9); n=1000
df=pd.DataFrame({'amount':np.random.lognormal(3.2,.8,n),'hour':np.random.randint(0,24,n),'merchant_risk':np.random.beta(2,8,n),'transactions_24h':np.random.poisson(3,n)+1,'country_change':np.random.binomial(1,.08,n)})
for i in np.random.choice(df.index,35,replace=False): df.loc[i,['amount','merchant_risk','transactions_24h','country_change']]=[df.amount.quantile(.98)*np.random.uniform(2,5),np.random.uniform(.65,.98),np.random.randint(12,30),1]
df.to_csv('data/transactions_sample.csv',index=False)
model=IsolationForest(contamination=.05,random_state=42).fit(df)
df['anomaly_score']=-model.decision_function(df); df['flagged']=model.predict(df)==-1
df['risk_reason']=df.apply(lambda r:', '.join([x for x in ['high amount' if r.amount>df.amount.quantile(.95) else '', 'risky merchant' if r.merchant_risk>.6 else '', 'velocity spike' if r.transactions_24h>10 else '', 'country change' if r.country_change else ''] if x]),axis=1)
df.sort_values('anomaly_score',ascending=False).head(50).to_csv('outputs/analyst_review_queue.csv',index=False)
print(df.flagged.value_counts())
