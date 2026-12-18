"""SQLAlchemy bound-parameter load of the star schema into local DuckDB."""
from sqlalchemy import create_engine,text
from pathlib import Path
from src.source import load_sources
from src.scd import build_versions,version_for

def load_db(path="fitness.duckdb"):
    # Build local derived db; do not alter input CSVs.
    p=Path(path)
    if p.exists(): p.unlink()
    engine=create_engine(f"duckdb:///{path}")
    people,items,events,changes=load_sources()
    start=min(x["day"] for x in events)
    end=max(x["day"] for x in events)
    branch_names=sorted({p["branch"] for p in people}|{e["branch"] for e in events}|{c["branch"] for c in changes})
    branches={name:i+1 for i,name in enumerate(branch_names)}
    versions,by_person,scd_stats=build_versions(people,changes,branches,start)
    item_by={i["item_id"]:{**i,"item_sk":sk+1} for sk,i in enumerate(items)}
    fact=[]
    for e in events:
        item=item_by[e["item_id"]]
        fact.append(dict(event_id=e["event_id"], person_sk=version_for(by_person,e["person_id"],e["day"]),
                         item_sk=item["item_sk"],event_branch_sk=branches[e["branch"]],event_day=e["day"],
                         quantity=e["quantity"],unit_price=item["price"],revenue=e["quantity"]*item["price"]))
    with engine.begin() as conn:
        for stmt in Path("schema.sql").read_text(encoding="utf-8").split(";"):
            if stmt.strip(): conn.execute(text(stmt))
        conn.execute(text("INSERT INTO dim_branch VALUES (:branch_sk,:branch_name)"),
                     [dict(branch_sk=sk,branch_name=name) for name,sk in branches.items()])
        conn.execute(text("""
            INSERT INTO dim_date
            SELECT CAST(d AS DATE), year(d), month(d), CAST(date_trunc('month', d) AS DATE), day(d)
            FROM generate_series(CAST(:start AS DATE),CAST(:end AS DATE),INTERVAL '1 day') AS t(d)
        """),{"start":start,"end":end})
        conn.execute(text("INSERT INTO dim_item VALUES (:item_sk,:item_id,:title,:category,:price)"),list(item_by.values()))
        conn.execute(text("""
            INSERT INTO dim_person VALUES (:person_sk,:person_id,:name,:home_branch_sk,:plan,
                                            :valid_from,:valid_to,:is_current)
        """),versions)
        insert=text("""INSERT INTO fact_visit VALUES (:event_id,:person_sk,:item_sk,:event_branch_sk,
                                       :event_day,:quantity,:unit_price,:revenue)""")
        for i in range(0,len(fact),2000):
            conn.execute(insert,fact[i:i+2000])
    return engine,scd_stats,dict(raw_people=len(people),raw_items=len(items),raw_events=len(events),
                                raw_changes=len(changes),start=str(start),end=str(end),branches=branch_names)
