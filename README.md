# Odoo Kurulum ve Bakım Runbook'u

[Seven Gates](https://sevengates.co) tarafından hazırlanan, STK'lar için Türkçe Odoo kurulum ve bakım rehberi. [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) ile üretilir, GitHub Pages'te yayınlanır:
**https://7gates.github.io/Odoo-Runbook/**

## İçerik

| Bölüm | Sürüm | Kapsam |
| --- | --- | --- |
| **Genel Kurulum** | Odoo 20 | Ubuntu 24.04 / Debian 13, PostgreSQL, Odoo (deb paketi veya kaynak kod), nginx, Let's Encrypt, Cloudflare güvenliği, yedekleme, bakım, sorun giderme, Odoo dokümantasyon bağlantıları |
| **STGM'ye Özel** | Odoo 19 | odoo.stgm.org.tr: DigitalOcean, Cloudflare, `stgm_odoo`, `project_task_start_date_7g`, hazır nginx dosyası |

Başka bir kuruluş eklemek için: `docs/<kuruluş>/` klasörü açın, sayfaları yazın, `mkdocs.yml` içindeki `nav` listesine yeni bir sekme ekleyin. Genel adımları tekrar yazmayın; Genel Kurulum'a bağlantı verin.

## Yerelde çalıştırma

```bash
pip install -r requirements.txt
mkdocs serve        # http://127.0.0.1:8000/Odoo-Runbook/
mkdocs build        # site/ klasörüne statik site
```

## PDF

İki PDF üretilir: `pdf/odoo-runbook-genel.pdf` ve `pdf/odoo-runbook-stgm.pdf`. Google Chrome (veya Chromium) gerekir.

```bash
python3 scripts/build_pdf.py
```

## Yayınlama (GitHub Pages)

`main` dalına her push, `.github/workflows/pages.yml` ile siteyi derleyip yayınlar. İlk kurulumda repo **Settings > Pages > Build and deployment > Source: GitHub Actions** olarak seçilmelidir.

## Doğrulama notu

Komutlar Odoo 20 ve Odoo 19 resmi dokümantasyonuyla ve kaynak kodla karşılaştırılmıştır; canlı sunucuda bu haliyle çalıştırılıp test edilmemiştir. Üretimde uygulamadan önce bir test sunucusunda deneyin.

## Lisans

İçerik [Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0)](LICENSE) lisansı altındadır (Odoo'nun kendi dokümantasyonu da CC BY-SA'dır). STGM ve Seven Gates logoları ilgili sahiplerine aittir ve bu lisansın kapsamı dışındadır.
