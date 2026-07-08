# -*- coding: utf-8 -*-
"""
Created on Wed Nov  3 12:56:23 2021

@author: loren
"""


from sklearn.datasets import load_iris
iris_dataset = load_iris()
iris_dataframe = pd.DataFrame(iris_dataset['data'], columns = iris_dataset.feature_names)
import seaborn as sns

iris_dataframe['target'] = iris_dataset['target']
sns.pairplot(iris_dataframe,hue='target')
