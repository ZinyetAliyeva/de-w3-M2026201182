"""Create the individual warehouse and record actual query and index evidence."""
import csv,json,statistics
from pathlib import Path
from time import perf_counter
from sqlalchemy import text
from src.load_db import load_db
from src.injection_demo import demo

def write_result(path, cols, rows):
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f); w.writerow(cols); w.writerows(rows)

def timed(conn,sql,n=3):
    trials=[]
    for _ in range(n):
        t=perf_counter()
        conn.execute(text(sql)).fetchall()
        trials.append(perf_counter()-t)
    return trials

def explain(conn,sql,path):
    results=conn.execute(text("EXPLAIN ANALYZE "+sql)).fetchall()
    path.write_text("\n".join(str(row[-1]) for row in results)+"\n",encoding="utf-8")

def main():
    evidence=Path("evidence"); evidence.mkdir(exist_ok=True)
    engine,scd,source=load_db()
    with engine.begin() as conn:
        counts={}
        for table in ("dim_branch","dim_date","dim_item","dim_person","fact_visit"):
            # Static trusted identifier list; all source values are bound parameters.
            counts[table]=conn.execute(text("SELECT COUNT(*) FROM "+table)).scalar_one()
        assert counts["fact_visit"]==source["raw_events"]
        assert conn.execute(text("SELECT COUNT(*) FROM dim_person WHERE is_current")).scalar_one()==source["raw_people"]
        assert conn.execute(text("""SELECT COUNT(*) FROM fact_visit f JOIN dim_person p ON f.person_sk=p.person_sk
             WHERE NOT (p.valid_from<=f.event_day AND f.event_day<p.valid_to)""")).scalar_one()==0
        stats={}
        sqls={}
        for path in sorted(Path("queries").glob("*.sql")):
            sql=path.read_text(encoding="utf-8").strip().rstrip(";")
            # Initial comment is fine for SELECT but strip it for EXPLAIN.
            sql="\n".join(line for line in sql.splitlines() if not line.lstrip().startswith("--"))
            sqls[path.stem]=sql
            result=conn.execute(text(sql))
            cols=list(result.keys()); rows=result.fetchall()
            write_result(evidence/(path.stem+".csv"),cols,rows)
            tri=timed(conn,sql)
            stats[path.stem]={"rows":len(rows),"trials_s":tri,"mean_s":statistics.mean(tri),"first_rows":[list(row) for row in rows[:5]]}
            print(path.name,cols,rows[:5],flush=True)
        slowest=max((name for name in sqls if name!="06_most_changed_person"),key=lambda name:stats[name]["mean_s"])
        sql=sqls[slowest]
        explain(conn,sql,evidence/"explain_before.txt")
        before=timed(conn,sql)
        conn.execute(text("CREATE INDEX idx_visit_day ON fact_visit(event_day)"))
        conn.execute(text("CREATE INDEX idx_visit_item ON fact_visit(item_sk)"))
        conn.execute(text("CREATE INDEX idx_visit_person ON fact_visit(person_sk)"))
        conn.execute(text("CREATE INDEX idx_visit_branch ON fact_visit(event_branch_sk)"))
        explain(conn,sql,evidence/"explain_after.txt")
        after=timed(conn,sql)
        total=conn.execute(text("SELECT SUM(revenue) FROM fact_visit")).scalar_one()
        inj=demo(conn)
        metrics=dict(student_id="M2026201182",domain="fitnes",source=source,counts=counts,scd=scd,
                     total_revenue=total,query_stats=stats,index=dict(slowest=slowest,
                       before_trials_s=before,after_trials_s=after,before_mean_s=statistics.mean(before),
                       after_mean_s=statistics.mean(after)),injection=inj)
        print(json.dumps(metrics,default=str,ensure_ascii=False,indent=2),flush=True)
        (evidence/"metrics.json").write_text(json.dumps(metrics,default=str,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    engine.dispose()
    print("PASS: all queries and SCD validity, local injection demonstration")

if __name__=="__main__":
    main()
