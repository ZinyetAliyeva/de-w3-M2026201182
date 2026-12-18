"""Read-only injection demo strictly against the generated local DuckDB."""
from sqlalchemy import text

def vulnerable_lookup(conn, branch):
    # Deliberately unsafe training example; no writes or external database.
    return conn.execute(text("SELECT branch_name FROM dim_branch WHERE branch_name = '"+branch+"'")).scalars().all()

def safe_lookup(conn, branch):
    return conn.execute(text("SELECT branch_name FROM dim_branch WHERE branch_name = :branch"),
                        {"branch":branch}).scalars().all()

def demo(conn):
    payload="' OR 1=1 --"
    unsafe=vulnerable_lookup(conn,payload)
    safe=safe_lookup(conn,payload)
    normal=safe_lookup(conn,"Səbail")
    assert len(unsafe)==3 and safe==[] and normal==["Səbail"]
    return dict(test_input=payload,unsafe_rows=len(unsafe),safe_rows=len(safe),normal_rows=len(normal))
