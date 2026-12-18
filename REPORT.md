# Həftə 3 — Fərdi hesabat
**Zinyət Əliyeva | M2026201182 | M656a4**

## 1. Domen və fakt dənəvərliyi
ID 2026201182 ilə müəllimin generatoru **fitnes** domenini, **Səbail, Xətai, Nəsimi** filiallarını yaratdı. Üzvlər müxtəlif filiallarda məşqləri ziyarət edirlər. Hər ziyarət üçün məşq, üzv, tarix, filial və miqdar qeyd olunur. Gəlir məşqin vahid qiyməti × miqdardır. Üzvün qeydiyyat filialı və abunə planı zamanla dəyişə bilər.
**Dənəvərlik:** fact_visit-in hər sətri tək unikal event_id ilə bir ziyarət hadisəsidir.

## 2. Sxem və parametrli yükləmə
[DDL](schema.sql), [ulduz sxemi](SCHEMA.md), [SQLAlchemy yükləmə](src/load_db.py). Dörd ölçü: dim_date, dim_item, dim_person, dim_branch; PK, FK, NOT NULL və CHECK var. Mənbədə 800 üzv, 300 məşq, 25 000 hadisə, 52 dəyişiklik mövcuddur. Tarixlər generate_series ilə 2026-01-01–2026-11-28 aralığında yaradılıb.

| Cədvəl | Sətir |
|---|---:|
| dim_branch | 3 |
| dim_date | 332 |
| dim_item | 300 |
| dim_person | 839 |
| fact_visit | 25 000 |

Ümumi gəlir: **1 231 178.29 AZN**. Pul DECIMAL ilə saxlanılır.

## 3. SCD2
52 dəyişiklikdən 13-də filial və plan eyni olduğuna görə yeni versiya açılmadı; 39 yeni versiya yaradıldı, eyni gündə birləşdirilən dəyişiklik 0. Hər üzvün bir cari versiyası və [başlanğıc, bitiş) intervalı var. Ən çox real dəyişiklik olan üzvlər arasında ən kiçik ID seçildi: **644**, iki dəyişiklik.

| Person SK | Filial | Plan | Başlanğıc | Bitiş (daxil deyil) |
|---:|---|---|---|---|
| 676 | Nəsimi | standart | 2026-01-01 | 2026-09-01 |
| 677 | Nəsimi | premium | 2026-09-01 | 2026-10-01 |
| 678 | Səbail | standart | 2026-10-01 | 9999-12-31 |

[Sorğu](queries/06_most_changed_person.sql) · [Nəticə](evidence/06_most_changed_person.csv).

## 4. Analitik SQL və faktiki ilk sətirlər

**a. Aylıq hadisə sayı və gəlir (CTE)** — [SQL](queries/01_monthly_branch.sql), [33 sətir](evidence/01_monthly_branch.csv).

| Filial | Ay | Hadisə | Gəlir AZN |
|---|---|---:|---:|
| Nəsimi | 2026-01 | 726 | 37 306.72 |
| Səbail | 2026-01 | 779 | 37 773.08 |
| Xətai | 2026-01 | 758 | 38 444.39 |

**b. Aylıq ilk 3 məşq (DENSE_RANK)** — [SQL](queries/02_monthly_top3.sql), [48 sətir](evidence/02_monthly_top3.csv). Meyar ümumi miqdardır; eyni miqdarda bərabər rank saxlanılır.

| Ay | Məşq | Miqdar | Rank |
|---|---|---:|---:|
| 2026-01 | məşq_124 | 44 | 1 |
| 2026-01 | məşq_114 | 39 | 2 |
| 2026-01 | məşq_271 | 38 | 3 |

**c. Filial üzrə aylıq gəlir artımı (LAG)** — [SQL](queries/03_monthly_growth.sql), [33 sətir](evidence/03_monthly_growth.csv).

| Filial | Ay | Gəlir AZN | Artım |
|---|---|---:|---:|
| Nəsimi | 2026-01 | 37 306.72 | NULL |
| Nəsimi | 2026-02 | 36 883.08 | −1.14% |
| Nəsimi | 2026-03 | 35 459.26 | −3.86% |

**d. İstifadə olunmamış məşqlər (anti-join / NOT EXISTS)** — [SQL](queries/04_unused_items.sql), [Nəticə](evidence/04_unused_items.csv). **0 sətir**: 300 məşqin hamısı ən azı bir dəfə istifadə olunub.

**e. Üzvün tarixi və cari filialı üzrə SCD2/SCD1:** [SQL](queries/05_scd_comparison.sql), [Nəticə](evidence/05_scd_comparison.csv).

| Filial | SCD2 tarixi AZN | SCD1 cari AZN | Fərq (SCD1−SCD2) |
|---|---:|---:|---:|
| Nəsimi | 426 939.73 | 424 027.11 | −2 912.62 |
| Səbail | 408 139.51 | 411 591.58 | +3 452.07 |
| Xətai | 396 099.05 | 395 559.60 | −539.45 |

İki variantın ümumi məbləği dəyişmir, filiallara aidiyyəti dəyişir. Burada üzvün qeydiyyat filialı müqayisə olunur; a və c sorğuları isə hadisənin real filialına əsaslanır.

**f. İndeksdən əvvəl/sonra EXPLAIN ANALYZE** — ən yavaş sorğu aylıq top-3 (ilk üç ölçmədə 0.006605 s orta). Dörd fakt indeksindən əvvəl 0.005512 s, sonra 0.006357 s (hər biri 3 ölçmənin ortası). EXPLAIN ANALYZE əvvəl 0.0079 s, sonra 0.0070 s; [əvvəl](evidence/explain_before.txt), [sonra](evidence/explain_after.txt). Plan hər ikisində Sequential Scan göstərir, çünki sorğu geniş aqreqasiyadır; indeksdən sabit sürət artımı müşahidə edilmədi.

## 5. Lokal test bazasında SQL injection
[Demo](src/injection_demo.py): yalnız sintetik DuckDB dim_branch SELECT sorğusu üzərində, sətir birləşdirmə ilə test girişindən 3 filial qaytarıldı. SQLAlchemy bound-parametr ilə eyni giriş 0 sətir, normal Səbail girişi 1 sətir qaytardı. Dəyişən dəyərlərin SQL mətninə birləşdirilməsi əvəzinə parametrli sorğu istifadə edilir.

## 6. Məsləhətlər və faktiki sübut
generate_series ilə 332 tarix bir SQL əmri ilə yaradıldı; Mermaid kodu ölçü əlaqələrini göstərdi; EXPLAIN ANALYZE geniş analitik sorğuda indeksin istifadə edilmədiyini göstərdi. [Bütün faktiki ölçmələr](evidence/metrics.json), [terminal jurnalı](screenshots/terminal-log.txt). Python 3.12.16 / DuckDB 1.2.2 / SQLAlchemy 2.0.46, ChatGPT Linux icra mühiti. Şəxsi kompüter şəkilləri və əl ilə çəkilmiş sxem tələbə tərəfindən əlavə edilməlidir.
