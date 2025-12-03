# 需要先安裝 duckdb 套件：pip install duckdb
# 需要先執行 ingest.py 將 Excel 檔案匯入 DuckDB 資料庫
# 建立 SQL 控制台，用來輸入 SQL 查詢 DuckDB 資料庫
# 如果要離開控制台，請輸入 exit 或 quit

import duckdb

con = duckdb.connect(r"#輸入你要存放的 duckdb 資料庫路徑/my.duckdb，需要與 ingest.py 相同")

# 測試連線並顯示資料表
print("✅ Connected DB")
print("✅ Tables:", con.execute("SHOW TABLES").fetchall())

# 如果有確定連到資料庫，開始進入 SQL 控制台
while True:
    # 如果有連線，提示使用者輸入 SQL 指令
    sql = input("SQL> ")
    # 離開控制台的指令
    if sql.lower() in ("exit", "quit"):
        # 退出控制台
        break
    # Error handling
    try:
        rows = con.execute(sql).fetchall()
        for r in rows:
            print(r)
    # Error handling
    except Exception as e:
        print("Error:", e)