# Ulduz sxemi — fitnes
Fakt cədvəli mərkəzdə, dörd ölçü ətrafda. Person ölçüsü üzvün SCD2 filialını da saxlayır. Bu kodlaşdırılmış sxem əl ilə çəkilmiş sxemin əvəzi deyil.

```mermaid
erDiagram
    DIM_DATE ||--o{ FACT_VISIT : event_day
    DIM_ITEM ||--o{ FACT_VISIT : item_sk
    DIM_PERSON ||--o{ FACT_VISIT : person_sk
    DIM_BRANCH ||--o{ FACT_VISIT : event_branch_sk
    DIM_BRANCH ||--o{ DIM_PERSON : home_branch_sk
    FACT_VISIT {
      int event_id PK
      int person_sk FK
      int item_sk FK
      int event_branch_sk FK
      date event_day FK
      int quantity
      decimal unit_price
      decimal revenue
    }
    DIM_PERSON {
      int person_sk PK
      int person_id
      string name
      int home_branch_sk FK
      string plan
      date valid_from
      date valid_to
      boolean is_current
    }
    DIM_ITEM {
      int item_sk PK
      int item_id
      string title
      string category
      decimal price
    }
    DIM_BRANCH {
      int branch_sk PK
      string branch_name
    }
    DIM_DATE {
      date day PK
      int year_num
      int month_num
      date month_start
      int day_num
    }
```
