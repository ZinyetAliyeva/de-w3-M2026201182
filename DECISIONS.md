# Qərar jurnalı — M2026201182
| Qərar | Rədd edilən alternativ | Səbəb və fərdi nəticə |
|---|---|---|
| Bir fakt sətri = bir ziyarət hadisəsi (event_id) | Aylıq filial aqreqasiyası fakt kimi | 25 000 hadisə, 33 filial-ay qrupu var. Hadisə dənəvərliyi saxlanmasa element və üzv təhlili itər. |
| Person surrogate key və ayrıca person_id | person_id-ni birbaşa PK etmək | 800 üzv üçün 839 tarixi versiya yaranır; təbii açar versiyanı ayırmır. |
| SCD Type 2, [valid_from, valid_to) | SCD1 üzərinə yazmaq | 52 xam dəyişiklikdən 39 yeni versiya, 13 eyni vəziyyət; cari filial yanaşması Səbailli üzvlərə gəliri 3 452.07 AZN fərqli aid edir. |
| DENSE_RANK ilə ilk üç müxtəlif istifadə miqdarı | ROW_NUMBER ilə mütləq 3 sətir | 11 ay üzrə 48 nəticə var: bərabər istifadə sayı olan məşqlər süni şəkildə kənarlaşdırılmır. |
| DECIMAL gəlir və parametrli SQLAlchemy | Float qiymət və SQL string birləşdirmə | Yekun 1 231 178.29 AZN dəqiqdir; lokal injection testi parametrli sorğuda 0 sətir qaytarır. |
| Hadisənin real filialı və üzvün tarixi/cari filialını ayırmaq | Hər ikisini bir sütuna endirmək | Hadisənin baş verdiyi filial ilə üzvün qeydiyyat filialı fərqli ola bilər. SCD müqayisəsi üzvün home branch-ına, aylıq CTE real hadisə filialına əsaslanır. |
