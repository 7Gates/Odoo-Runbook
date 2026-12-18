# Özel modül: project_task_start_date_7g

Seven Gates tarafından STGM için yazılmış modül; STGM veritabanında kuruludur (sürüm 19.0.1.0.0).

## Kurulum

```bash
sudo cp -r project_task_start_date_7g /opt/odoo/custom-addons/
sudo chown -R odoo: /opt/odoo/custom-addons/project_task_start_date_7g
sudo systemctl restart odoo
```

Odoo'da **Uygulamalar > Uygulama Listesini Güncelle** yapın, sonra modülü arayıp kurun.

## Güncelleme

Modülün yeni sürümünü aynı klasörün üzerine kopyaladıktan sonra:

```bash
sudo -u odoo odoo -c /etc/odoo/odoo.conf -d stgm_odoo -u project_task_start_date_7g --stop-after-init
sudo systemctl restart odoo
```

!!! warning
    Önce test kopyasında deneyin ve yedek alın.
