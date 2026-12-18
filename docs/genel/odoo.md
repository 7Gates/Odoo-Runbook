# 2. Odoo kurulumu (Odoo 20)

İki yol vardır. **Yöntem A (deb paketi)** daha basittir ve çoğu kuruluş için önerilir. **Yöntem B (kaynak kod)** sürümü `git` ile izlemek veya kodu kendiniz yönetmek isteyenler içindir. Her ikisi de Ubuntu 24.04 ve Debian 13 üzerinde aynıdır.

!!! note "Resmi kaynaklar"
    [Packages](https://www.odoo.com/documentation/20.0/administration/on_premise/packages.html) ve [Source install](https://www.odoo.com/documentation/20.0/administration/on_premise/source.html) sayfaları.

## Yöntem A: deb paketi (önerilen)

Resmi Odoo 20 nightly deb deposu eklenir ve paket kurulur. Kurulum `odoo` sistem kullanıcısını, PostgreSQL rolünü, `/etc/odoo/odoo.conf` dosyasını ve `odoo` servisini oluşturur.

```bash
wget -q -O - https://nightly.odoo.com/odoo.key | sudo gpg --dearmor -o /usr/share/keyrings/odoo-archive-keyring.gpg
echo 'deb [signed-by=/usr/share/keyrings/odoo-archive-keyring.gpg] https://nightly.odoo.com/20.0/nightly/deb/ ./' | sudo tee /etc/apt/sources.list.d/odoo.list
sudo apt update && sudo apt -y install odoo
```

Yapılandırma dosyası paketle birlikte gelir: bkz. [Yapılandırma](#yapilandirma).

## Yöntem B: kaynak koddan

### 1) Gerekli paketler

```bash
sudo apt -y install git python3-pip libldap2-dev libpq-dev libsasl2-dev nodejs npm
sudo npm install -g rtlcss
```

`rtlcss` yalnızca sağdan sola yazılan diller (Arapça, İbranice) için gereklidir.

### 2) Odoo kullanıcısı ve kodu indirme

```bash
sudo adduser --system --group --home /opt/odoo --shell /bin/bash odoo
sudo -u odoo git clone --depth 1 --branch 20.0 https://github.com/odoo/odoo.git /opt/odoo/odoo
```

`--branch 20.0` Odoo 20'nin kararlı dalıdır. Güncellemek için sonradan `git pull` yapılır ([Bakım](bakim.md)).

### 3) Python bağımlılıkları

Odoo'nun kendi betiği, `debian/control` dosyasındaki paketleri `apt` ile kurar (pip'ten daha güvenlidir):

```bash
cd /opt/odoo/odoo && sudo ./setup/debinstall.sh
```

### 4) PostgreSQL kullanıcısı

```bash
sudo -u postgres createuser -d -R -S odoo
```

### 5) Dizinler

```bash
sudo mkdir -p /etc/odoo /var/log/odoo /var/lib/odoo /opt/odoo/custom-addons
sudo chown -R odoo: /etc/odoo /var/log/odoo /var/lib/odoo /opt/odoo/custom-addons
```

### 6) Yapılandırma dosyasını üretme

```bash
sudo -u odoo python3 /opt/odoo/odoo/odoo-bin -c /etc/odoo/odoo.conf --save --stop-after-init \
  --db_user=odoo --data-dir=/var/lib/odoo --logfile=/var/log/odoo/odoo.log \
  --addons-path=/opt/odoo/odoo/addons,/opt/odoo/custom-addons
```

!!! warning "Odoo 20'de `-s` kısa seçeneği kaldırıldı"
    Önceki sürümlerde `odoo-bin -s --stop-after-init` yapılandırma dosyasını `~/.odoorc` olarak üretirdi. **Odoo 20'de yalnızca uzun biçim `--save` vardır** (Odoo 19'daki `-s` artık yok), ve dosyayı varsayılan olarak kullanıcının yapılandırma dizinine (Linux'ta `~/.config/Odoo/odoo.conf`) yazar. Bu yüzden her zaman `-c /etc/odoo/odoo.conf` ile hedef dosyayı açıkça verin. Dosya yoksa `-c` tek başına hata verir; dosyayı oluşturmak için `--save` gerekir.
    Bu davranış Odoo 20 kaynak kodunun (`odoo/tools/config.py`) incelenmesiyle doğrulanmıştır.

### 7) Servis (systemd)

```bash
sudo tee /etc/systemd/system/odoo.service > /dev/null <<'EOF'
[Unit]
Description=Odoo 20
After=network.target postgresql.service

[Service]
Type=simple
User=odoo
Group=odoo
ExecStart=/usr/bin/python3 /opt/odoo/odoo/odoo-bin -c /etc/odoo/odoo.conf
Restart=always

[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload
```

## Yapılandırma: /etc/odoo/odoo.conf { #yapilandirma }

```bash
sudo nano /etc/odoo/odoo.conf
```

Dosyada aşağıdaki değerleri ayarlayın (var olan satırları değiştirin, tekrarlamayın):

```ini
[options]
admin_passwd = <güçlü-ana-parola>
proxy_mode = True
workers = 3
http_port = 8069
gevent_port = 8072
list_db = False
data_dir = /var/lib/odoo
addons_path = /usr/lib/python3/dist-packages/odoo/addons,/opt/odoo/custom-addons
limit_time_cpu = 600
limit_time_real = 1200
```

| Ayar | Neden |
| --- | --- |
| `proxy_mode = True` | nginx arkasında doğru istemci IP'si ve https adresi için |
| `workers` | Yaklaşık `(CPU çekirdek sayısı x 2) + 1`. |
| `gevent_port = 8072` | `/websocket` isteklerinin işleneceği port |
| `list_db = False` | Veritabanı listesini dışarıya göstermez |
| `data_dir` | Filestore konumunu açıkça sabitler: `/var/lib/odoo/filestore/<veritabanı>` |
| `addons_path` | **Yöntem A:** yukarıdaki değer. **Yöntem B:** `/opt/odoo/odoo/addons,/opt/odoo/custom-addons` (6. adımda üretilen değeri koruyun) |

!!! danger "workers > 0 olmalı"
    `workers = 0` ise websocket işçisi (8072) başlamaz ve gerçek zamanlı bildirimler çalışmaz.

## Özel modüller

```bash
sudo mkdir -p /opt/odoo/custom-addons
sudo cp -r modul_adi /opt/odoo/custom-addons/
sudo chown -R odoo: /opt/odoo/custom-addons
sudo systemctl restart odoo
```

Ardından Odoo'da **Uygulamalar > Uygulama Listesini Güncelle** ile modül görünür hale gelir (geliştirici modu gerekir).

## Servisi başlatma

```bash
sudo systemctl enable --now odoo
sudo systemctl status odoo --no-pager
```

## İlk giriş

1. Tarayıcıdan alan adını açın (nginx ve TLS adımından sonra) ve veritabanını oluşturun.
2. Yönetici hesabında **2FA**'yı açın (Ayarlar > Kullanıcılar).
3. Gerekli uygulamaları kurun, kullanıcıları davet edin.
