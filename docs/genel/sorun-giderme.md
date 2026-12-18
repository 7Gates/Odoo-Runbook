# 6. Sorun giderme

| Belirti | Olası neden | Çözüm |
| --- | --- | --- |
| Bildirimler/sohbet canlı güncellenmiyor | `workers = 0` veya `/websocket` ayarı eksik | [nginx yapılandırmasını](nginx.md) uygulayın; `workers > 0` ve `gevent_port = 8072` olduğundan emin olun |
| 502 Bad Gateway | Odoo servisi çalışmıyor | `systemctl status odoo`; `journalctl -u odoo -n 100` |
| Girişte yanlış adres veya http bağlantıları | `proxy_mode` kapalı veya `X-Forwarded-Proto` eksik | `proxy_mode = True`; nginx başlıklarını kontrol edin |
| Dosya yüklenmiyor | nginx boyut sınırı | `client_max_body_size 100m;` |
| Yavaşlık, zaman aşımı | İşçi veya bellek yetersiz | `workers` ve `limit_*` değerlerini, sunucu boyutunu gözden geçirin |
| Modül görünmüyor | `addons_path` veya izin hatası | Yolu ve `odoo` kullanıcısının okuma iznini kontrol edin; Uygulama Listesini Güncelle |

## Hızlı kontroller

```bash
sudo systemctl status odoo --no-pager
sudo ss -tlnp | grep -E '8069|8072'
sudo nginx -t
```

Destek talebine şunları ekleyin: URL, yapılan işlem, hata ekran görüntüsü ve ilgili log satırları.

## Odoo 20'ye özgü notlar

- `odoo-bin -s` ile yapılandırma dosyası üretilemiyorsa: Odoo 20'de `-s` yoktur, `--save` kullanın ([Odoo kurulumu](odoo.md)).
- Kurulum "Python 3.12 gerekli" veya PostgreSQL sürümü hatası veriyorsa: işletim sistemi eski (ör. Debian 12) olabilir; [gereksinimlere](index.md#gereksinimler) bakın.
