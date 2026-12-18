# Əl ilə sxem və ekran sübutları

`terminal-log.txt` faktiki ChatGPT Linux terminalının çıxışıdır (ID, whoami, date, domen, test və sorğu nəticələri); bu, tələbənin öz kompüterindən çəkilmiş ekran görüntüsü deyil.

1. [SCHEMA.md](../SCHEMA.md) əsasında kağızda fakt cədvəlini mərkəzdə, dörd ölçünü ətrafda çəkin. PK/FK oxlarını əlavə edin.
2. Sağ yuxarıda **Zinyət Əliyeva, M2026201182 və tarix** öz əlinizlə yazın.
3. Foto çəkib `screenshots/star-schema.jpg` kimi əlavə edin.
4. Öz kompüterinizdə terminal görüntüləri üçün ID, whoami və tarix görünsün:

```powershell
Write-Output "M2026201182"
whoami
Get-Date
python gen_w3.py 2026201182
python -m src.run_lab
```

Linux/macOS-da `date` istifadə olunmalıdır. Həqiqi ekran şəkillərini bu qovluğa əlavə edin.
