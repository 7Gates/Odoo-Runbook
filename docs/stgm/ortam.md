# Ortam bilgileri

| Konu | Değer |
| --- | --- |
| Adres | `odoo.stgm.org.tr` |
| Sunucu | DigitalOcean droplet, Ubuntu LTS |
| DNS / vekil | Cloudflare (alan adı Cloudflare'in arkasında) |
| Veritabanı | `stgm_odoo` |
| Odoo sürümü | 19.0 |
| Kurulu uygulamalar | Proje, Discuss, Takvim, To-Do, Analitik Muhasebe |
| Özel modül | `project_task_start_date_7g` (Seven Gates), sürüm 19.0.1.0.0 |

Genel Kurulum'daki `odoo.ornek.org` yerine `odoo.stgm.org.tr`, `ornek_odoo` yerine `stgm_odoo` yazın.

## Cloudflare notları

Güvenlik ayarlarının tamamı için [Cloudflare güvenlik kurulumu](cloudflare.md) sayfasına bakın.

- DNS kaydı Cloudflare'de, droplet IP'sine işaret eder (turuncu bulut = vekil açık).
- **SSL/TLS modu: Full (strict)** olmalıdır; sunucuda geçerli bir sertifika (Let's Encrypt veya Cloudflare Origin sertifikası) bulunur. `Flexible` modu yönlendirme döngülerine yol açar.
- Websocket, Cloudflare'de varsayılan olarak açıktır; Network ayarında kapalı değilse ek işlem gerekmez.
- Cloudflare vekili üzerinden gelen istek boyutu, planın sınırıyla ( Free/Pro: 100 MB) sınırlıdır; nginx'teki `client_max_body_size 100m` bu sınıra denktir.
- Sertifika yenileme (`certbot`) Cloudflare vekili açıkken de çalışır; `renew --dry-run` başarısız olursa geçici olarak vekili kapatıp deneyin.

!!! note "Teyit edin"
    Cloudflare plan sınırları ve SSL modu zaman içinde değişebilir; mevcut ayarı Cloudflare panelinden kontrol edin.

## STGM'ye özel adımlar

1. Droplet: 4 GB RAM, 2 vCPU, 80 GB disk ile başlanır (kullanıcı sayısına göre büyütülür).
2. Genel Kurulum adım 1-2'yi uygulayın; `odoo.conf` içindeki `workers`, `limit_*` ve `data_dir` değerlerini droplet boyutuna göre teyit edin.
3. nginx için [hazır STGM yapılandırmasını](nginx.md) kullanın.
4. Veritabanını `stgm_odoo` adıyla oluşturun, yönetici hesabında 2FA'yı açın.
5. [Özel modülü](modul.md) kurun.
