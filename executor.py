import pandas as pd
from db import validate_sql, execute_sql

def run_and_export_csv(sql: str, out_path: str, allowed_tables=None):
    if not validate_sql(sql, allowed_tables=allowed_tables):
        raise ValueError("SQL failed validation")
    if sql == "NOT_ABLE_TO_CREATE_SQL":
        df = pd.DataFrame([{"status":"NOT_ABLE_TO_CREATE_SQL"}])
        df.to_csv(out_path, index=False)
        return out_path, 0
    cols, rows = execute_sql(sql)
    df = pd.DataFrame(rows, columns=cols)
    df.to_csv(out_path, index=False)
    return out_path, len(df)