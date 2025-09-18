from sqlalchemy import create_engine, text, inspect
import sqlite3
import sqlparse
import sqlglot
from pathlib import Path 
from config import DB_URL, ALLOWED_TABLES, MAX_ROWS
from langchain.utilities import SQLDatabase

# engine = create_engine(DB_URL, pool_pre_ping=True)


def get_schema_snippet():
    # dbfilepath = (Path(__file__).parent/"studentdb").absolute()
    # print(dbfilepath)
    # creator = lambda: sqlite3.connect(f"file:{dbfilepath}?mode =ro",uri=True)
    # engine = create_engine("sqlite:///",creator=creator)
    # inspector = inspect(engine)
    # print(inspector.get_table_names())
    # tables = (ALLOWED_TABLES if ALLOWED_TABLES else inspector.get_table_names())
    # lines = []
    # for t in tables:
    #     try:
    #         cols = [c["name"] for c in inspector.get_columns(t)]
    #         lines.append(f"TABLE {t}({', '.join(cols)})")
    #         print(lines)
    #     except Exception:
    #         continue
    db = SQLDatabase.from_uri("sqlite:///studentdb")
    schema = db.get_table_info()
    return schema

DISALLOWED_KEYWORDS = {"insert","update","delete","drop","alter","truncate","create","grant","revoke","merge",";","--"}

def validate_sql(sql: str, allowed_tables=None) -> bool:
    s = sql.strip()
    print("Validate SQL Call", s.lower())
    if s == "NOT_ABLE_TO_CREATE_SQL":
        return True
    if not s.lower().startswith("select"):
        return False
    low = s.lower()
    for kw in DISALLOWED_KEYWORDS:
        if kw in low:
            print("kw is in low")
            return False
    parsed = sqlparse.parse(s)
    print("parsed",parsed)
    print("len of parsed",len(parsed))
    if len(parsed) != 1:
        return False
    try:
        tree = sqlglot.parse_one(s)
        print("tree",tree)
        referenced = [t.name.lower() for t in tree.find_all(sqlglot.exp.Table)]
        print("referenced",referenced)
        if allowed_tables:
            allowed_tables_lower = [i.lower() for i in allowed_tables]
            print("allowed_tables",allowed_tables_lower)
            for r in referenced:
                if r not in allowed_tables_lower:
                    print(r)
                    return False
    except Exception:
        return False
    return True

def enforce_limit(sql: str, max_rows=MAX_ROWS) -> str:
    if sql == "NOT_ABLE_TO_CREATE_SQL":
        return sql
    low = sql.lower()
    if "limit" in low or "fetch" in low or "top " in low:
        return sql
    return f"{sql} LIMIT {max_rows}"

def execute_sql(sql: str):
    dbfilepath = (Path(__file__).parent/"studentdb").absolute()
    # print("dbpath",dbfilepath)
    creator = lambda: sqlite3.connect(f"file:{dbfilepath}?mode =ro",uri=True)
    engine = create_engine("sqlite:///",creator=creator)
    # inspector = inspect(engine)
    final_sql = enforce_limit(sql)
    if final_sql == "NOT_ABLE_TO_CREATE_SQL":
        return [], []
    with engine.connect() as conn:
        res = conn.execute(text(final_sql))
        cols = res.keys()
        rows = res.fetchall()
    return cols, rows