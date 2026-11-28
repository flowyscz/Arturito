from sklearn import datasets
from sklearn.linear_model import LinearRegression
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

DataSet = datasets.load_breast_cancer()

#print(DataSet.keys())
#print (DataSet['data'])
#print (DataSet['target'])
#print (DataSet['frame'])
#print (DataSet['target_names'])
#print (DataSet['DSCR'])
#print (DataSet['feature'])
#print (DataSet['_names'])
#print (DataSet['filename'])
cancer_df = pd.DataFrame(np.c_[DataSet['data'],DataSet['target']], columns=np.append
(DataSed['feature_names'],['target']))
print(cancer_df.head(6))
print(cancer_df.tail(6))
print(cancer_df.info())
print(cancer_df.describe())
sns.pairplot(cancer_df, hue='target')
#sns.pairplot(cancer_df, hue='target' , vars=['mean radius' , 'mean
# perimeter' , 'mean area' , 'mean smoothness'])
#plt.title('Prueba de Cancer)
#sns.countplot(cancer_df['target'])
#plt.figure(figsize=(28,8))
#sns.countplot(cancer_df[mean radius'])
#cancer_df2 = cancer_df.drop(['target'],axis=1)
#print("La forma del 'cance df2' es : ", cancer_df2.shape)
#plt.figure(figsize=(16,5))
#grafico = sns.barplot(x = cancer_df2.corwith(cancet_df.target).index,y= cancer_df2.
#corrwith(cancer_dg.target), alpha=0,8)
#grafico.tick_params(labelrotation = 90)
plt.show()

