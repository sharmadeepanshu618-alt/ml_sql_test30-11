import numpy as np
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

connection_url=URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="Deepanshu@2802",
    host="127.0.0.1",
    port=3306,
    database="ml_test"
)

engine=create_engine(connection_url)

query="select * from insurance"

df=pd.read_sql(query,engine)

print(df.head(3))