# nginx yapılandırması

`odoo.stgm.org.tr` için doğru nginx kurulumu. Mantığı [Genel Kurulum > nginx ve TLS](../genel/nginx.md) sayfasında anlatılmıştır; aşağıdaki dosya STGM'ye uyarlanmış, çalışan halidir.

[:material-download: nginx_stgm.conf dosyasını indir](nginx_stgm.conf){ .md-button }

```nginx title="/etc/nginx/sites-available/odoo.stgm.org.tr"
--8<-- "stgm/nginx_stgm.conf"
```

!!! note "Notlar"
    - `map $http_upgrade $connection_upgrade` bloğu nginx yapılandırmasında **yalnızca bir kez** bulunmalıdır. Sunucuda başka bir dosyada zaten varsa bu dosyadan silin.
    - `listen 443`, `ssl_certificate` ve `# managed by Certbot` satırlarını certbot yönetir; elle değiştirmeyin.
    - Cloudflare vekili açık olduğundan sertifikayı certbot ile alırken geçici sorun yaşanırsa [Ortam bilgileri](ortam.md) sayfasına bakın.

## Uygulama ve doğrulama

```bash
sudo nginx -t && sudo systemctl reload nginx
```

Tarayıcıda **Geliştirici Araçları > Ağ > WS** sekmesinde `/websocket` isteği **101 Switching Protocols** dönmelidir.
