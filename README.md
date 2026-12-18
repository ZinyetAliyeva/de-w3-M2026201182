# Həftə 3 — Ulduz sxemi və analitik SQL
**Zinyət Əliyeva • M2026201182 • M656a4**

Fərdi domen: **fitnes** — üzv, məşq, ziyarət; filiallar Səbail, Xətai və Nəsimi. Müəllimin dəyişdirilməmiş generatoru ID-nin rəqəm hissəsi ilə işləyir.

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python gen_w3.py 2026201182
python -m unittest discover -s tests -v
python -m src.run_lab
```

- `schema.sql`: DuckDB DDL, PK/FK/NOT NULL/CHECK.
- `SCHEMA.md`, `schema.mmd`: kodla çəkilmiş sxem; tələbənin əl ilə çəkəcəyi sxem üçün nümunə.
- `src/source.py`, `src/scd.py`, `src/load_db.py`: SQLAlchemy parametrli yükləmə və SCD2.
- `queries/`: altı ayrı SQL sorğusu.
- `src/injection_demo.py`: yalnız yaradılan lokal fitnes bazasında oxuma sorğusu ilə təhlükəsizlik testi.
- `evidence/`: sorğu nəticələri və indeksdən əvvəl/sonra EXPLAIN ANALYZE.
- `REPORT.md`, `DECISIONS.md`, `AI_USAGE.md`, `screenshots/`: hesabat, qərarlar, real icra jurnalı.
- `tests/test_scd.py`: tarix sərhədi və eyni dəyişiklik testi.

Xam CSV-lər və yaradılan DuckDB bazası commit edilmir. Bu ölçmələr ChatGPT Linux mühitində aparılıb. Müəllimin tələbi olan əl ilə çəkilmiş sxem və şəxsi kompüter ekran görüntüləri tələbə tərəfindən əlavə edilməlidir.
