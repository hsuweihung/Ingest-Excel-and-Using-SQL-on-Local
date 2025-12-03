# 需要先安裝 duckdb 套件：pip install duckdb
# 執行 ingest.py 以將資料夾內所有 Excel 檔案的 TestData 工作表匯入 DuckDB 資料庫的 all_data 資料表中

import os
import duckdb

FOLDER = r"輸入你要讀取的資料夾路徑"
DB_PATH = "#輸入你要存放的 duckdb 資料庫路徑/my.duckdb"

con = duckdb.connect(DB_PATH)

# 建立 All_data 資料表(if not exists)，此為範例結構，請依實際需求調整
con.execute("""
CREATE TABLE IF NOT EXISTS all_data (
    ID INTEGER,
    Name VARCHAR,
    Value DOUBLE,
    Date DATE,
    source_file VARCHAR
);
""")

# 逐一處理資料夾內的 Excel 檔案
for f in os.listdir(FOLDER):
    if not f.endswith(".xlsx"):
        continue

    path = os.path.join(FOLDER, f)

# 將資料匯入 all_data 資料表
    con.execute("""
        INSERT INTO all_data 
        SELECT
            ID,
            Name,
            CAST(Value AS DOUBLE),
            Date,
            ?
        FROM read_xlsx(?, sheet='# 填入你要匯入的工作表名稱')
    """, [f, path])

con.close()

# 印出完成訊息並驗證資料是否成功匯入
print("All Excel ingested into my.duckdb")

# 測試是否連到 DuckDB
import duckdb
con = duckdb.connect("my.duckdb")