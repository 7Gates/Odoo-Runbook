# Odoo Kurulum ve Bakım Runbook'u

Bu site, sivil toplum kuruluşlarının (STK) kendi sunucularında **Odoo Community** kurmasını ve sürdürmesini anlatır. Her kod bloğunun sağ üstündeki düğmeyle komutu tek tıkla kopyalayabilirsiniz.

<div class="grid cards" markdown>

-   **Genel Kurulum**

    **Odoo 20.** Her kuruluş için geçerli adımlar: Ubuntu/Debian, PostgreSQL, Odoo, nginx, TLS, Cloudflare, yedekleme, bakım.

    [Genel Kurulum'a git](genel/index.md)

-   **STGM'ye Özel**

    **Odoo 19.** odoo.stgm.org.tr ortamı: DigitalOcean, Cloudflare, `stgm_odoo` veritabanı, özel modül.

    [STGM'ye Özel'e git](stgm/index.md)

</div>

## Nasıl kullanılır

1. **Yeni bir kuruluş** iseniz Genel Kurulum bölümünü sırayla izleyin. Örnek değerler (`odoo.ornek.org`, `ornek_odoo`) kendi değerlerinizle değiştirilir.
2. **STGM** ortamını sürdürüyorsanız doğrudan STGM'ye Özel bölümüne gidin.
3. Başka bir kuruluş için ortam sayfası eklemek, `docs/` altına yeni bir klasör açıp `mkdocs.yml` içindeki `nav` listesine eklemek kadar basittir.

!!! warning "Üretimde çalıştırmadan önce"
    Komutlar Odoo resmi dokümantasyonuyla ([Packages](https://www.odoo.com/documentation/20.0/administration/on_premise/packages.html), [Deploy](https://www.odoo.com/documentation/20.0/administration/on_premise/deploy.html)) karşılaştırılmıştır, ancak canlı sunucuda bu rehber olduğu gibi test edilmemiştir. Önce bir test sunucusunda deneyin; yedek almadan hiçbir şeyi değiştirmeyin.
