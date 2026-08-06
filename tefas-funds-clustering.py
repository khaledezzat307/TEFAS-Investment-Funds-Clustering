from sklearn.cluster import KMeans
from sklearn.preprocessing import  PolynomialFeatures,StandardScaler
from joblib import load,dump
import pandas as pd
import numpy as np
t1=pd.read_csv('tefas - 1.csv')
t2=pd.read_csv('tefas - 2.csv')
t3=pd.read_csv('tefas - 3.csv')
t_cols=list(t1.columns)
merged_tefas=t1.merge(t2,on=t_cols[:2]).merge(t3,on=t_cols[:2])
merged_tefas.to_csv('merged-tefas.csv',index=False)
translated_cols_names=load('tefas-translated-columns-names.pkl')
names_dict={}
for index in range(len(translated_cols_names)):
    names_dict[f'{merged_tefas.columns[index]}']=translated_cols_names[index]
merged_tefas=merged_tefas.rename(columns=names_dict)
merged_tefas.to_csv('merged-translated-tefas.csv',index=False)
cols=merged_tefas.columns
def replace_comma(s):
    s=s.replace(',','.')
    return s
def dash(s):
    if s=='-':
        return 0
    else:
        return s

merged_tefas[cols[2]]=merged_tefas[cols[2]].apply(replace_comma)
merged_tefas[cols[3]]=merged_tefas[cols[3]].apply(replace_comma)
merged_tefas[cols[4]]=merged_tefas[cols[4]].apply(replace_comma)
merged_tefas[cols[5]]=merged_tefas[cols[5]].apply(replace_comma)
merged_tefas[cols[6]]=merged_tefas[cols[6]].apply(replace_comma)
merged_tefas[cols[7]]=merged_tefas[cols[7]].apply(replace_comma)
def dot_comma(s):
    s=s.replace('.','')
    s=s.replace(',','.')
    return s
merged_tefas[cols[8]]=merged_tefas[cols[8]].apply(dot_comma)
merged_tefas[cols[13]]=merged_tefas[cols[13]].apply(dot_comma)
merged_tefas[cols[14]]=merged_tefas[cols[14]].apply(dot_comma)
merged_tefas[cols[15]]=merged_tefas[cols[15]].apply(replace_comma)
merged_tefas[cols[16]]=merged_tefas[cols[16]].apply(dot_comma)
merged_tefas[cols[17]]=merged_tefas[cols[17]].apply(dot_comma)
merged_tefas[cols[18]]=merged_tefas[cols[18]].apply(replace_comma)
merged_tefas[cols[19]]=merged_tefas[cols[19]].apply(replace_comma)
for i in range(2,len(cols)):
    merged_tefas[cols[i]]=merged_tefas[cols[i]].apply(dash)
    merged_tefas[cols[i]]=merged_tefas[cols[i]].apply(float)

merged_tefas.to_csv('final-tefas.csv',index=False)
cols2=list(merged_tefas.columns)
km=KMeans(random_state=101,n_clusters=4)
scaler2=StandardScaler()
x=merged_tefas.drop(cols2[:2],axis=1)
scaled_x2=scaler2.fit_transform(x)
merged_tefas['label']=km.fit_predict(scaled_x2)
dump(list(x.columns),'columns-names-of-tefas-funds-clutering.pkl')
dump(km,'kmeans-clustering-model-tefas-funds-clustering.pkl')
dump(scaler2,'standard-scaler-of-tefas-funds-clustering.pkl')
