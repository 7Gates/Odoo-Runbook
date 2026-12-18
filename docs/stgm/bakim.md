# Bakım takvimi

Genel [bakım takvimi](../genel/bakim.md) STGM için aşağıdaki değerlerle uygulanır.

| Konu | STGM değeri |
| --- | --- |
| Veritabanı | `stgm_odoo` |
| Filestore | `/var/lib/odoo/filestore/stgm_odoo` |
| Loglar | `/var/log/odoo/odoo.log`, `/var/log/nginx/odoo.error.log` |
| Sunucu | DigitalOcean droplet; snapshot veya Spaces ile sunucu dışı kopya |
| Özel modül | `project_task_start_date_7g`; her Odoo güncellemesinden sonra çalıştığını kontrol edin |

## Yedek

```bash
sudo mkdir -p /backup
sudo -u postgres pg_dump -Fc stgm_odoo > /backup/stgm_odoo_$(date +%F).dump
sudo tar czf /backup/filestore_$(date +%F).tgz -C /var/lib/odoo/filestore stgm_odoo
```

## Güncelleme

```bash
sudo -u odoo odoo -c /etc/odoo/odoo.conf -d stgm_odoo -u all --stop-after-init
sudo systemctl restart odoo
```

Önce test kopyasında çalıştırın.
