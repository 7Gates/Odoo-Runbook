# 5. Bakım ve güncelleme

## Bakım takvimi

| Sıklık | Görev | Nasıl |
| --- | --- | --- |
| Günlük | Veritabanı yedeği | `pg_dump` + filestore kopyası; snapshot veya depolamaya aktarım ([Yedekleme](yedekleme.md)) |
| Haftalık | Yedek geri yükleme testi | Ayrı bir test veritabanına geri yükleyip giriş yapın |
| Haftalık | Log kontrolü | `/var/log/odoo/odoo.log` ve `/var/log/nginx/odoo.error.log` |
| Aylık | İşletim sistemi güncellemeleri | `apt upgrade`, ardından Odoo ve nginx kontrolü |
| Aylık | Kullanıcı ve yetki gözden geçirme | Ayrılan personeli arşivleyin, 2FA durumunu kontrol edin |
| Çeyreklik | Odoo güncellemesi | Önce test kopyasında deneyin, sonra canlıya alın |
| Yıllık | TLS sertifikası | certbot otomatik yeniler; `certbot renew --dry-run` ile doğrulayın |

## İşletim sistemi güncellemesi

```bash
sudo apt update && sudo apt -y upgrade
sudo systemctl status odoo nginx postgresql --no-pager
```

## Log bakma

```bash
sudo tail -n 100 /var/log/odoo/odoo.log
sudo tail -n 100 /var/log/nginx/odoo.error.log
sudo journalctl -u odoo -n 100 --no-pager
```

## Aynı sürüm içinde modül güncelleme

!!! warning "Önce yedek, önce test"
    Bu komutu önce bir **test kopyasında** çalıştırın. Canlıda çalıştırmadan önce tam yedek alın.

```bash
sudo -u odoo odoo -c /etc/odoo/odoo.conf -d ornek_odoo -u all --stop-after-init
sudo systemctl restart odoo
```

Yalnızca tek modülü güncellemek için `-u modul_adi` kullanın.

!!! note "Kaynak koddan kurulum"
    Kaynak koddan kurduysanız (Yöntem B) `odoo` komutu yerine `/opt/odoo/odoo/odoo-bin` kullanın ve önce kodu güncelleyin:

    ```bash
    sudo -u odoo git -C /opt/odoo/odoo pull --ff-only
    sudo -u odoo python3 /opt/odoo/odoo/odoo-bin -c /etc/odoo/odoo.conf -d ornek_odoo -u all --stop-after-init
    sudo systemctl restart odoo
    ```

## Ana sürüm yükseltme

Örneğin 19'dan 20'ye geçiş sıradan bir güncelleme değildir; veritabanı dönüştürmesi gerektirir ve **ayrı bir proje** olarak planlanır.
