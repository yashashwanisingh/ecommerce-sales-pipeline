import pandas as pd
from sqlalchemy import create_engine

# Load cleaned file
df = pd.read_csv("../data/cleaned_sales.csv")

# RDS connection
engine = create_engine(
    "mysql+pymysql://admin:Yashashwani123@ecommerce-db.cbe240o8sruy.ap-south-1.rds.amazonaws.com/ecommerce_db"
)

# Upload data
df.to_sql(
    "sales_data",
    con=engine,
    if_exists="append",
    index=False
)

print("Data loaded successfully")
