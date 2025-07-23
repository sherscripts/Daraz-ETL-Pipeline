#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd



# In[3]:


daraz_df=pd.read_csv("raw_data.csv")


# In[4]:


daraz_df.head(10)


# In[5]:


null_values=daraz_df.isnull().sum()
print(null_values)


# In[6]:


daraz_df['price']=daraz_df['price'].str.replace('Rs. ','').str.replace(',','').astype(float)


# In[7]:


daraz_df.head()


# In[8]:


def clean_unitsold(unit_sold):
    try:
        unit_sold=unit_sold.replace(' sold','')
        if 'K' in unit_sold:
          return float(unit_sold.replace('K',''))*1000
        return float(unit_sold)
    except:
        return 0

    
daraz_df['unit_sold']=daraz_df['unit_sold'].apply(clean_unitsold)


# In[9]:


daraz_df.head(50)


# In[10]:


daraz_df.dtypes


# In[11]:


daraz_df['rating_count']=daraz_df['rating_count'].astype(int)


# In[12]:


daraz_df.duplicated().sum()


# In[13]:


daraz_df['author'] = daraz_df['title'].str.extract(r'By (.+)')


# In[14]:


daraz_df['author']=daraz_df['author'].fillna('Unknown')


# In[15]:


daraz_df.head(100)


# In[16]:


daraz_df.describe()
daraz_df[(daraz_df['unit_sold'] == 0) & (daraz_df['stars'] >= 4)]


# In[17]:


daraz_df=daraz_df[~((daraz_df['unit_sold']==0)&(daraz_df['rating_count']<=1))]


# In[18]:


daraz_df[(daraz_df['unit_sold'] == 0) & (daraz_df['stars'] >= 4)]


daraz_df.duplicated().sum()


# In[26]:

daraz_df.drop_duplicates(inplace= True)




daraz_df.to_csv("cleaned_books_data.csv")


# In[30]:


from sqlalchemy import create_engine,text
engine=create_engine("postgresql+psycopg2://airflow:airflow@postgres:5432/airflow")



# In[33]:

with engine.connect() as conn:
    conn.execute(text("DROP VIEW IF EXISTS top_selling "))
    conn.execute(text("DROP VIEW IF EXISTS surrogate "))
    conn.execute(text("DROP VIEW IF EXISTS hidden_gems "))
    conn.execute(text("DROP VIEW IF EXISTS get_books"))


daraz_df.to_sql("cleaned_books_data", con=engine, index=False, if_exists="replace")







