# 4. Yedekleme

Odoo yedeği iki parçadır: **veritabanı** ve **filestore** (yüklenen dosyalar). İkisi de olmadan geri yükleme eksik kalır.

```bash
sudo mkdir -p /backup
sudo -u postgres pg_dump -Fc ornek_odoo > /backup/ornek_odoo_$(date +%F).dump
sudo tar czf /backup/filestore_$(date +%F).tgz -C /var/lib/odoo/filestore ornek_odoo
```

!!! tip "Sunucu dışı kopya"
    Yedekler aynı sunucuda kalırsa sunucu kaybında onlar da kaybolur. Bulut sağlayıcının snapshot'ı veya nesne depolama (ör. S3 uyumlu) ile ikinci bir kopya tutun.

## Günlük otomatik yedek

`sudo crontab -e` ile ekleyin (her gün 03:00; 14 günden eski yedekler silinir):

```cron
0 3 * * * sudo -u postgres pg_dump -Fc ornek_odoo > /backup/ornek_odoo_$(date +\%F).dump && tar czf /backup/filestore_$(date +\%F).tgz -C /var/lib/odoo/filestore ornek_odoo && find /backup -type f -mtime +14 -delete
```

## Geri yükleme (test için)

```bash
sudo -u postgres createdb ornek_odoo_test
sudo -u postgres pg_restore -d ornek_odoo_test /backup/ornek_odoo_YYYY-MM-DD.dump
sudo mkdir -p /var/lib/odoo/filestore/ornek_odoo_test
sudo tar xzf /backup/filestore_YYYY-MM-DD.tgz -C /var/lib/odoo/filestore/ornek_odoo_test --strip-components=1
sudo chown -R odoo: /var/lib/odoo/filestore/ornek_odoo_test
```

Geri yüklenen veritabanına girip giriş yapılabildiğini kontrol edin. Test bittiğinde silin:

```bash
sudo -u postgres dropdb ornek_odoo_test
sudo rm -rf /var/lib/odoo/filestore/ornek_odoo_test
```
