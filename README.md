# DevOps Observability & Security Alerting Stack (Prometheus + Grafana + FastAPI)

Üretim (production) standartlarında **Observability (Gözlemlenebilirlik)** ve **Güvenlik Alarm (Mini-SIEM)** altyapısı. FastAPI uygulamasının performans metriklerini, `5xx` sunucu hatalarını ve `/admin` yetkisiz erişim (`401`) denemelerini **Prometheus** ile toplar, **Grafana**'da kodla otomatik kurulan (*Provisioned*) veri kaynağıyla görselleştirir ve kural bazlı kritik/güvenlik alarmları üretir.

## Mimari

```
[Kullanici / Trafik]
         |
         v  (Port 8000: /, /yavas, /hata, /admin, /metrics)
   [ FastAPI API ]  <-- Prometheus Instrumentator (/metrics)
         ^
         |  (Her 5 saniyede bir metrik cekimi - scrape)
  [ Prometheus :9090 ]  <-- alert_rules.yml (ApiDown, 5xx, 401 Security Alert)
         ^
         |  (Otomatik Provisioned Datasource)
   [ Grafana :3000 ]    <-- Canli Metrik & Izleme Komuta Merkezi
```

## Özellikler
- **Otomatik Metrik Toplama:** `prometheus-fastapi-instrumentator` ile HTTP durum kodları (`2xx`, `4xx`, `5xx`), endpoint bazlı trafik ve yanıt gecikmeleri canlı ölçülür.
- **Grafana Provisioning (Kodla Kurulum):** Elle arayüzden ayar yapmadan `grafana/provisioning/datasources/datasource.yml` üzerinden Prometheus veri kaynağı otomatik bağlanır.
- **DevOps & Güvenlik (Mini-SIEM) Alarm Kuralları (`prometheus/alert_rules.yml`):**
  - `ApiServisiCoktu` *(Critical)* — API 10 saniyeden fazla yanıt vermezse tetiklenir.
  - `SunucuHatasi5xx` *(Warning)* — Son 2 dakikada `5xx` sunucu hatası oluşursa tetiklenir.
  - `YetkisizAdminErisimi` *(Security)* — `/admin` adresine son 2 dakikada 3+ kez yetkisiz (`401`) erişim denenirse tetiklenir.

## Çalıştırma

```bash
# 1. Tum servisleri derle ve arka planda baslat
docker compose up -d --build

# 2. Servislerin calistigini dogrula
docker compose ps
```

## Erişim Adresleri
- **API:** `http://localhost:8000` (`/` • `/yavas` • `/hata` • `/admin` • `/metrics`)
- **Prometheus (Targets & Alerts):** `http://localhost:9090/targets` ve `http://localhost:9090/alerts`
- **Grafana:** `http://localhost:3000` *(Varsayılan giriş: `admin` / `admin`)*

## Canlı Alarm Testi (Simülasyon)

```bash
# 1. Yetkisiz erisim (401) guvenlik alarmi tetikleme:
# Tarayicidan http://localhost:8000/admin adresini 4 kez yenileyin,
# 15 saniye sonra http://localhost:9090/alerts ekraninda "YetkisizAdminErisimi" FIRING olur.

# 2. Servis cokmesi (Critical) alarmi tetikleme:
docker compose stop api
# 15 saniye sonra "ApiServisiCoktu" FIRING olur. Geri acmak icin:
docker compose start api
```

## Temizleme

```bash
docker compose down -v
```
