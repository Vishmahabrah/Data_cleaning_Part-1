#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# In[2]:


df=pd.read_csv("/Users/pritamkumarsaha/Downloads/train.csv")
df


# In[3]:


df.shape


# In[4]:


df.head(6)


# In[5]:


pd.set_option("display.max_columns",None)
pd.set_option("display.max_rows",None)


# In[6]:


df.head(6)


# In[7]:


df.tail(6)


# In[8]:


df.info()


# In[9]:


df.isnull().sum()


# In[10]:


df.isnull()


# In[11]:


plt.figure(figsize=(25,25))
sns.heatmap(df.isnull())


# In[14]:


null_var = df.isnull().sum()/df.shape[0]*100
null_var


# In[15]:


drop_columns=null_var[null_var>20].keys()
#drop_columns = null_var[null_var > 20].index
drop_columns


# In[16]:


df2_drop_clm2=df.drop(columns = drop_columns)
df2_drop_clm2


# In[17]:


df2_drop_clm2.shape


# In[19]:


sns.heatmap(df2_drop_clm2.isnull())


# In[21]:


df3_drop_row=df2_drop_clm2.dropna()
df3_drop_row


# In[24]:


df3_drop_row.shape


# In[22]:


plt.figure(figsize=(25,25))
sns.heatmap(df3_drop_row.isnull())


# In[25]:


df3_drop_row.isnull().sum().sum()


# In[45]:


df3_drop_row.select_dtypes(include=['int64','float64']).columns


# In[44]:


sns.displot(df['MSSubClass'])


# In[30]:


sns.displot(df3_drop_row['MSSubClass'])


# In[31]:


sns.displot(df['MSSubClass'])


# In[32]:


sns.displot(df3_drop_row['MSSubClass'])


# In[52]:


num_var=['Id', 'MSSubClass', 'LotFrontage', 'LotArea', 'OverallQual',
       'OverallCond', 'YearBuilt', 'YearRemodAdd', 'MasVnrArea', 'BsmtFinSF1',
       'BsmtFinSF2', 'BsmtUnfSF', 'TotalBsmtSF', '1stFlrSF', '2ndFlrSF',
       'LowQualFinSF', 'GrLivArea', 'BsmtFullBath', 'BsmtHalfBath', 'FullBath',
       'HalfBath', 'BedroomAbvGr', 'KitchenAbvGr', 'TotRmsAbvGrd',
       'Fireplaces', 'GarageYrBlt', 'GarageCars', 'GarageArea', 'WoodDeckSF',
       'OpenPorchSF', 'EnclosedPorch', '3SsnPorch', 'ScreenPorch', 'PoolArea',
       'MiscVal', 'MoSold', 'YrSold', 'SalePrice']

plt.figure(figsize=(25,25))

for i,var in enumerate(num_var):
 plt.subplot(10,4,i+1)
 sns.displot(df[var],bins=10)
 sns.displot(df3_drop_row[var],bins=20)


# In[54]:


df3_drop_row.select_dtypes(include=["object"]).columns


# In[55]:


df["MSZoning"].value_counts()/df3_drop_row.shape[0]*100


# In[56]:


pd.concat([df['MSZoning'].value_counts()/df.shape[0]*100,df3_drop_row['MSZoning'].value_counts()/df3_drop_row.shape[0]*100],axis=1,keys=['MSZoning_org','MSZoning_clean'])


# In[71]:


def cat_var_dist(var):
    return pd.concat([df[var].value_counts()/df.shape[0]*100,df3_drop_row[var].value_counts()/df3_drop_row.shape[0]*100],axis=1,keys=[var+'_org',var+'clean'])



# In[72]:


cat_var_dist('MSZoning')


# In[ ]:





# In[ ]:




