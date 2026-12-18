# 3. nginx ve TLS

Ubuntu 24.04 ve Debian 13'te adımlar aynıdır. nginx, 443 portunda TLS'i sonlandırır; normal istekleri Odoo'nun 8069 portuna, `/websocket` isteklerini 8072 portuna iletir.

## Doğru nginx kurulumu

!!! note "Kural"
    nginx'te bir `location` içinde tek bir `proxy_set_header` bile varsa, sunucu seviyesindeki tüm `proxy_set_header` satırları o blokta geçersiz olur. Bu yüzden başlıkların **her `location` içinde yeniden yazılması** gerekir.

### 1) `http {}` seviyesine: websocket haritası

Dosya: `/etc/nginx/conf.d/websocket_map.conf`

!!! warning
    Bu `map` tüm nginx yapılandırmasında **yalnızca bir kez** tanımlanmalıdır. Aynı sunucuda başka Odoo siteleri varsa tekrar eklemeyin.

```nginx
map $http_upgrade $connection_upgrade {
    default upgrade;
    ''      close;
}
```

### 2) Site dosyası

Dosya: `/etc/nginx/sites-available/odoo.ornek.org` (sonra `sites-enabled` altına bağlanır). `odoo.ornek.org` yerine kendi alan adınızı yazın.

```nginx
server {
    server_name  odoo.ornek.org;

    access_log  /var/log/nginx/odoo.access.log;
    error_log   /var/log/nginx/odoo.error.log;

    proxy_buffers 16 128k;
    proxy_buffer_size 256k;
    proxy_redirect off;
    proxy_http_version 1.1;

    proxy_connect_timeout 2500;
    proxy_send_timeout    2500;
    proxy_read_timeout    2500;
    send_timeout          2500;
    keepalive_timeout     2500;

    client_max_body_size 100m;

    location / {
        proxy_set_header Host              $host;
        proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
        proxy_set_header X-Real-IP         $remote_addr;
        proxy_set_header X-Forwarded-Host  $host;
        proxy_set_header X-Forwarded-Proto https;
        proxy_pass http://127.0.0.1:8069;
    }

    location /websocket {
        proxy_set_header Upgrade           $http_upgrade;
        proxy_set_header Connection        $connection_upgrade;
        proxy_set_header Host              $host;
        proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
        proxy_set_header X-Real-IP         $remote_addr;
        proxy_set_header X-Forwarded-Host  $host;
        proxy_set_header X-Forwarded-Proto https;
        proxy_pass http://127.0.0.1:8072;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/odoo.ornek.org /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```

## TLS (Let's Encrypt)

certbot, 443 sunucu bloğunu ve `ssl_certificate` satırlarını kendisi ekler; bu satırlara dokunmayın.

```bash
sudo certbot --nginx -d odoo.ornek.org
```

Otomatik yenilemeyi doğrulayın:

```bash
sudo certbot renew --dry-run
```

## Doğrulama

```bash
sudo nginx -t && sudo systemctl reload nginx
```

Tarayıcıda **Geliştirici Araçları > Ağ > WS** sekmesinde `/websocket` isteği **101 Switching Protocols** dönmelidir.
