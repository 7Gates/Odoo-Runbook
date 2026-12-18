# Genel Kurulum (Odoo 20)

Her kuruluşa uygulanabilen kurulum akışı. Hedef: Ubuntu veya Debian üzerinde, nginx arkasında, TLS ile çalışan, yedekli bir **Odoo 20 Community**.

!!! info "Sürüm"
    Bu bölüm **Odoo 20.0** içindir. Komutlar Odoo 20 resmi dokümantasyonuyla karşılaştırılmıştır (bkz. [Odoo dokümantasyonu](dokumanlar.md)). Odoo 19 kullanan ortamlar için (ör. STGM) `20.0` yerine `19.0` yazın ve [STGM'ye Özel](../stgm/index.md) bölümüne bakın.

## Gereksinimler

| Gereksinim | Değer | Not |
| --- | --- | --- |
| İşletim sistemi | **Ubuntu 24.04 LTS** veya **Debian 13 (trixie)** | Debian 12 uygun değildir: Python 3.11 ve PostgreSQL 15 içerir, Odoo 20 için Python 3.12+ ve PostgreSQL 16+ gerekir |
| Python | **3.12 veya üstü** | Ubuntu 24.04: 3.12, Debian 13: 3.13 |
| PostgreSQL | **16 veya üstü** | Ubuntu 24.04: 16, Debian 13: 17 |
| Sunucu | 4 GB RAM, 2 vCPU, 80 GB disk (başlangıç) | Kullanıcı sayısına göre büyütülür |
| Alan adı | Örn. `odoo.ornek.org` | A kaydı sunucu IP'sine |
| nginx | Ters vekil | 443 portunda TLS |
| TLS sertifikası | Let's Encrypt (`certbot`) | Ücretsiz, otomatik yenilenir |
| Cloudflare (isteğe bağlı) | DNS + vekil + WAF | [Cloudflare güvenlik kurulumu](cloudflare.md) |
| pgvector (isteğe bağlı) | PostgreSQL eklentisi | Yalnızca Odoo'nun yapay zekâ özellikleri için |
| wkhtmltopdf 0.12.6 (isteğe bağlı) | PDF raporları | Başlık/alt bilgi için yama uygulanmış 0.12.6 gerekir |

## Mimari

| Bileşen | Görev | Port |
| --- | --- | --- |
| nginx | TLS sonlandırma, ters vekil (reverse proxy) | 443 |
| Odoo HTTP işçileri | Web ve RPC istekleri | 8069 (yalnızca 127.0.0.1) |
| Odoo gevent işçisi | `/websocket` (gerçek zamanlı bildirimler, sohbet) | 8072 (yalnızca 127.0.0.1) |
| PostgreSQL | Veritabanı | 5432 (yalnızca yerel) |

## Örnek değerler

Bu bölümde aşağıdaki örnek değerler kullanılır; kendi değerlerinizle değiştirin.

| Örnek | Anlamı |
| --- | --- |
| `odoo.ornek.org` | Odoo'nun yayınlanacağı alan adı |
| `ornek_odoo` | Veritabanı adı |
| `/etc/odoo/odoo.conf` | Odoo yapılandırma dosyası |

## Adımlar

1. [Sunucu hazırlığı](sunucu.md) (Ubuntu ve Debian)
2. [Odoo kurulumu](odoo.md) (deb paketi veya kaynak koddan)
3. [nginx ve TLS](nginx.md)
4. [Cloudflare güvenlik kurulumu](cloudflare.md) (isteğe bağlı, önerilir)
5. [Yedekleme](yedekleme.md)
6. [Bakım ve güncelleme](bakim.md)
7. [Sorun giderme](sorun-giderme.md)
8. [Odoo dokümantasyonu](dokumanlar.md)
