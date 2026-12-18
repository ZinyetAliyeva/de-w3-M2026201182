"""Build Type-2 membership history with exclusive validity intervals."""
from collections import defaultdict
from datetime import date

def build_versions(people,changes,branch_ids,start):
    # If multiple changes occur on the same date, the last source row wins.
    daily=defaultdict(dict)
    for change in changes:
        daily[change["person_id"]][change["day"]]=(change["branch"],change["plan"])
    versions=[]; by_person=defaultdict(list)
    skipped=0; sk=0
    for person in people:
        pid=person["person_id"]
        timeline=[(start,(person["branch"],person["plan"]))]
        for day,state in sorted(daily[pid].items()):
            if state==timeline[-1][1]:
                skipped+=1
                continue
            if day<start:
                timeline[0]=(start,state)
            elif day==timeline[-1][0]:
                timeline[-1]=(day,state)
            else:
                timeline.append((day,state))
        for i,(day,state) in enumerate(timeline):
            sk+=1
            end=timeline[i+1][0] if i+1<len(timeline) else date(9999,12,31)
            row=dict(person_sk=sk,person_id=pid,name=person["name"],
                     home_branch_sk=branch_ids[state[0]],plan=state[1],
                     valid_from=day,valid_to=end,is_current=i==len(timeline)-1)
            versions.append(row); by_person[pid].append(row)
    return versions,by_person,dict(raw_changes=len(changes),
             same_day_collapsed=len(changes)-sum(map(len,daily.values())),
             unchanged_skipped=skipped,actual_versions_added=len(versions)-len(people))

def version_for(by_person,pid,day):
    matches=[v for v in by_person[pid] if v["valid_from"]<=day<v["valid_to"]]
    if len(matches)!=1:
        raise ValueError(f"Expected exactly one SCD version: {pid}, {day}")
    return matches[0]["person_sk"]
