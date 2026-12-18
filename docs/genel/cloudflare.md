# 4. Cloudflare güvenlik kurulumu (isteğe bağlı, önerilir)

Cloudflare'i sunucunuzun önüne koymak; DDoS koruması, WAF (web uygulama güvenlik duvarı), bot koruması ve gizlenmiş sunucu IP'si sağlar. Aşağıdaki adımlar [nginx ve TLS](nginx.md) kurulumu **bittikten sonra** uygulanır.

!!! warning "Sıra önemlidir"
    Adımları sırayla uygulayın ve her adımdan sonra siteyi test edin. Kendinizi sunucudan kilitlememek için güvenlik duvarı adımından (5) önce sunucu sağlayıcınızın web konsoluna erişiminizin olduğundan emin olun.

## 1) DNS ve vekil

Cloudflare panelinde **DNS > Records**: `odoo` için sunucu IP'sini gösteren bir **A** kaydı oluşturun ve **Proxied** (turuncu bulut) açık olsun.

## 2) SSL/TLS modu: Full (strict)

**SSL/TLS > Overview > Full (strict)**. Sunucuda geçerli bir sertifika olmalıdır:

- Let's Encrypt (`certbot`, [nginx ve TLS](nginx.md) adımı) Cloudflare vekili açıkken de çalışır; **veya**
- Cloudflare **Origin CA** sertifikası (SSL/TLS > Origin Server): oluşturulan sertifika ve anahtarı sunucuya kopyalayıp nginx'te `ssl_certificate` ve `ssl_certificate_key` olarak gösterin.

`Flexible` modunu **kullanmayın**; yönlendirme döngülerine ve şifresiz sunucu trafiğine yol açar.

## 3) Kenar (edge) ayarları

**SSL/TLS > Edge Certificates**:

- **Always Use HTTPS**: açık
- **Minimum TLS Version**: 1.2
- **Automatic HTTPS Rewrites**: açık
- **HSTS**: yalnızca her şeyin https ile çalıştığını doğruladıktan sonra açın

**Network** sayfasında **WebSockets** açık olmalıdır (varsayılan olarak açıktır). Odoo'nun gerçek zamanlı özellikleri buna bağlıdır.

## 4) nginx'te gerçek istemci IP'si

Cloudflare vekili açıkken sunucuya gelen bağlantıların IP'si Cloudflare'inkidir. Odoo ve loglar gerçek ziyaretçiyi görsün diye nginx'e Cloudflare IP aralıklarını güvenilir kabul ettirin:

```bash
{
  for ip in $(curl -s https://www.cloudflare.com/ips-v4) $(curl -s https://www.cloudflare.com/ips-v6); do
    echo "set_real_ip_from $ip;"
  done
  echo "real_ip_header CF-Connecting-IP;"
} | sudo tee /etc/nginx/conf.d/cloudflare_realip.conf
sudo nginx -t && sudo systemctl reload nginx
```

!!! note
    Cloudflare IP aralıkları nadiren değişir: [cloudflare.com/ips](https://www.cloudflare.com/ips/). Bu komutu birkaç ayda bir tekrar çalıştırın.

## 5) Sunucuyu yalnızca Cloudflare'e açma

Saldırganın Cloudflare'i atlayıp sunucu IP'sine doğrudan bağlanmasını engellemek için 80 ve 443 portlarını yalnızca Cloudflare IP'lerine açın. SSH (22) etkilenmez.

```bash
for ip in $(curl -s https://www.cloudflare.com/ips-v4) $(curl -s https://www.cloudflare.com/ips-v6); do
  sudo ufw allow proto tcp from $ip to any port 80,443
done
sudo ufw delete allow 80/tcp
sudo ufw delete allow 443/tcp
sudo ufw status numbered
```

!!! tip "Bulut güvenlik duvarı"
    Sunucu sağlayıcınızın bulut güvenlik duvarı (ör. DigitalOcean Cloud Firewall) varsa aynı kuralı orada tanımlamak daha rahattır: gelen 80/443 yalnızca Cloudflare IP aralıklarından, gelen 22 yalnızca yönetici IP'lerinden.

## 6) WAF ve bot koruması

**Security > WAF > Custom rules**:

| Kural | İfade | Eylem |
| --- | --- | --- |
| Veritabanı yöneticisini kapat | `(http.request.uri.path contains "/web/database")` | Block |
| Giriş denemelerini sınırla | `/web/login` için Rate limiting: örn. 10 saniyede 5 istek | Block (1 dk) |

Ayrıca **Security > Bots > Bot Fight Mode**'u açın. Yönetici paneline yalnızca belirli kişilerin erişmesini istiyorsanız Cloudflare Zero Trust **Access** ile `/odoo` veya `/web` yolunu koruyabilirsiniz (isteğe bağlı).

## 7) Önbellek

Odoo dinamik bir uygulamadır. **"Cache Everything"** kuralı eklemeyin; Cloudflare'in varsayılanı (yalnızca statik dosyalar) yeterlidir.

## 8) Doğrulama

```bash
curl -sI https://odoo.ornek.org | grep -i -E 'HTTP|server|cf-ray'
```

`server: cloudflare` ve bir `cf-ray` başlığı görmelisiniz. Sunucuya doğrudan bağlanmanın engellendiğini kontrol edin (zaman aşımı beklenir):

```bash
curl -sk -m 10 --resolve odoo.ornek.org:443:SUNUCU_IP https://odoo.ornek.org -o /dev/null -w '%{http_code}\n'
```

## Notlar ve sınırlar

- Cloudflare vekili üzerinden istek gövdesi planın sınırıyla (Free ve Pro: 100 MB) sınırlıdır; nginx'teki `client_max_body_size 100m` bununla uyumludur.
- Sertifika yenileme (`certbot renew --dry-run`) 80 portuna ihtiyaç duyar. 5. adımda 80 portunu yalnızca Cloudflare'e açtığınız için HTTP-01 doğrulaması Cloudflare üzerinden gelir ve çalışır.
- Plan sınırları ve panel menüleri zamanla değişebilir; güncel bilgi için [Cloudflare dokümantasyonuna](https://developers.cloudflare.com/) bakın.
