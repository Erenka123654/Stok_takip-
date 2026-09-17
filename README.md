# ServisTakip

ServisTakip, teknik servisler için Cloudflare bağlantılı bir Windows masaüstü istemcisi ve çok kiracılı API projesidir. Masaüstü uygulaması Electron ile açılır; React arayüzü, Hono API, D1 veritabanı ve özel R2 dosyaları Cloudflare üzerinde kalır. İnternet bağlantısı gerekir.

## Bu sürümde çalışan akışlar

- İşletme kaydı, giriş, çıkış ve oturum iptali
- Tenant ve şube kapsamlı müşteri, cihaz ve servis kayıtları
- Teknisyen atama, arıza tespiti, durum geçmişi ve notlar
- Süreli teklif bağlantısı ve müşteri onay/ret kaydı
- Tedarikçi kaydı, stoktan parça kullanımı, stok düzeltme ve şubeler arası transfer
- Parçalı ödeme, ödeme iadesi ve kullanılan parçanın stoka iadesi
- Takip kodu ve telefon son dört hanesiyle müşteri sorgusu
- Özel R2 fotoğrafı, A4/termal PDF belge üretimi ve garanti kaydı
- Dashboard, temel raporlar, abonelik ve kullanım limitleri
- Şube, personel, özel servis durumu ve platform yönetimi ekranları
- Windows kurulum paketi ve ilk açılışta sunucu adresi ayarı

Bu bir **0.1.0 ön sürümüdür**. Özgün kapsamın tamamı henüz uygulanmadı: bildirim gönderimi, kapsamlı raporlar ve CSV dışa aktarımı eksik. Bazı yönetim ekranları temel ekleme/listeleme işlemleriyle sınırlıdır. Üretim yayını öncesi [güvenlik kontrol listesi](docs/SECURITY.md) tamamlanmalıdır.

## Klasörler

| Yol | İçerik |
| --- | --- |
| `desktop/` | Electron masaüstü kabuğu, ilk açılış ayarı ve simge |
| `src/client/` | React arayüzü |
| `src/worker/` | Cloudflare Worker API ve PDF üretimi |
| `migrations/` | D1 şema ve planlar |
| `tests/` | Birim ve HTTP smoke testleri |
| `docs/` | Mimari, dağıtım, API ve güvenlik notları |

## Yerel geliştirme (PowerShell)

Node.js 22+ gerekir. D1/R2 yerel emülasyonu için Cloudflare oturumu zorunlu değildir.

```powershell
npm install --cache .npm-cache
Copy-Item .dev.vars.example .dev.vars
```

`.dev.vars` içindeki iki farklı gizli anahtarı rastgele en az 32 baytlık değerlerle değiştirin. Dosya Git tarafından yok sayılır.

```powershell
npm run db:migrate
npm run db:seed
npm run build
npm run worker:dev
```

İkinci terminalde `npm run dev` komutunu, üçüncü terminalde şunu çalıştırın:

```powershell
$env:SERVISTAKIP_URL = 'http://localhost:5173'
npm run desktop:dev
```

Geliştirme seed hesabı `owner@example.invalid`, şifresi `DemoPass!2026` değeridir. Seed yalnızca yerel `db:seed` komutuyla oluşturulur. Üretimde çalıştırılmamalıdır.

## Test

```powershell
npm run typecheck
npm test
npm run test:smoke
```

Smoke testi için `npm run worker:dev` açık olmalıdır. Her çalıştırmada yeni test tenant'ları oluşturur.

## Windows kurulum paketi

```powershell
npm run desktop:package
```

Paket `release/ServisTakip-Setup-0.1.0.exe` konumunda oluşur. İlk açılışta Cloudflare üzerinde yayınlanmış ServisTakip HTTPS adresini girin. Paket bu sürümde kod imzası taşımıyor. Ayrıntılar için [masaüstü rehberine](docs/DESKTOP.md) bakın.

Cloudflare kurulumu için [dağıtım rehberine](docs/DEPLOY.md) bakın. API uçları [API belgesinde](docs/API.md) listelenmiştir.
