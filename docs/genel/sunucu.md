# 1. Sunucu hazırlığı

## Sunucu

- İşletim sistemi: **Ubuntu 24.04 LTS** veya **Debian 13 (trixie)**. Odoo 20 için Python 3.12+ ve PostgreSQL 16+ gerekir ([gereksinimler](index.md#gereksinimler)).
- Başlangıç boyutu: 4 GB RAM, 2 vCPU, 80 GB disk. Kullanıcı sayısına göre büyütülür.
- Alan adının **A kaydı** sunucunun IP adresine yönlendirilir.
- Güvenlik duvarı yalnızca **22, 80 ve 443** portlarına izin verir. 8069, 8072 ve 5432 dışarıya açılmaz.

Sürümleri doğrulayın:

```bash
lsb_release -ds
python3 --version      # 3.12 veya üstü
```

## Temel paketler ve güvenlik duvarı

=== "Ubuntu 24.04 LTS"

    ```bash
    sudo apt update && sudo apt -y upgrade
    sudo apt -y install postgresql postgresql-client nginx certbot python3-certbot-nginx wget gnupg git ufw
    ```

=== "Debian 13"

    Debian'da `sudo` kurulu gelmeyebilir; önce `root` olarak ekleyin:

    ```bash
    su -
    apt update && apt -y install sudo
    usermod -aG sudo KULLANICI_ADINIZ
    exit
    ```

    Oturumu kapatıp açtıktan sonra:

    ```bash
    sudo apt update && sudo apt -y upgrade
    sudo apt -y install postgresql postgresql-client nginx certbot python3-certbot-nginx wget gnupg git ufw
    ```

Güvenlik duvarını açın (SSH bağlantınızı kaybetmemek için önce 22):

```bash
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
```

## PostgreSQL

Sürüm 16 veya üstü olmalıdır:

```bash
psql --version
sudo systemctl status postgresql --no-pager
```

!!! tip "Yapay zekâ özellikleri (isteğe bağlı)"
    Odoo'nun yapay zekâ özelliklerini kullanacaksanız `pgvector` eklentisi gerekir: `sudo apt -y install postgresql-NN-pgvector` (NN = PostgreSQL sürümünüz, ör. `16` veya `17`). Gerekmiyorsa atlayın.
