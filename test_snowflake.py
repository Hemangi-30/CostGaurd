import os, snowflake.connector
from dotenv import load_dotenv
load_dotenv()
con = snowflake.connector.connect(
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
)
print(con.cursor().execute("SELECT CURRENT_VERSION()").fetchone())