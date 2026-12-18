# Cloudflare güvenlik kurulumu (STGM)

[Genel Cloudflare güvenlik kurulumunun](../genel/cloudflare.md) STGM değerleriyle uygulanmış hâli. `odoo.ornek.org` yerine **`odoo.stgm.org.tr`** kullanılır.

!!! note "Hedef yapılandırma"
    Aşağıdakiler olması gereken (hedef) ayarlardır. Mevcut durumu Cloudflare panelinden ve DigitalOcean panelinden teyit edin; ayarları tek tek, her adımdan sonra siteyi test ederek uygulayın.

## STGM değerleri

| Konu | Değer |
| --- | --- |
| Alan adı | `odoo.stgm.org.tr` (A kaydı, **Proxied**) |
| SSL/TLS modu | **Full (strict)** |
| Sertifika | Let's Encrypt (`certbot --nginx -d odoo.stgm.org.tr`) |
| Sunucu | DigitalOcean droplet |
| Websocket | Cloudflare > Network > WebSockets: açık |

## nginx gerçek IP dosyası

```bash
{
  for ip in $(curl -s https://www.cloudflare.com/ips-v4) $(curl -s https://www.cloudflare.com/ips-v6); do
    echo "set_real_ip_from $ip;"
  done
  echo "real_ip_header CF-Connecting-IP;"
} | sudo tee /etc/nginx/conf.d/cloudflare_realip.conf
sudo nginx -t && sudo systemctl reload nginx
```

## DigitalOcean Cloud Firewall

Droplet'e bir **Cloud Firewall** bağlayın:

| Yön | Port | Kaynak |
| --- | --- | --- |
| Gelen | 80, 443 (TCP) | Yalnızca [Cloudflare IP aralıkları](https://www.cloudflare.com/ips/) |
| Gelen | 22 (TCP) | Yalnızca yönetici IP'leri |
| Giden | Tümü | Varsayılan |

Bu kural sunucunun doğrudan IP'si üzerinden Cloudflare'in atlanmasını engeller. Kuralı ekledikten sonra `https://odoo.stgm.org.tr` adresinin çalıştığını doğrulayın.

## WAF kuralları

- `(http.request.uri.path contains "/web/database")` → **Block**
- `/web/login` için rate limiting (ör. 10 saniyede 5 istek) → Block (1 dk)
- **Bot Fight Mode**: açık

STGM'de `list_db = False` olduğu için veritabanı yöneticisi zaten kapalıdır; WAF kuralı ikinci katmandır.
