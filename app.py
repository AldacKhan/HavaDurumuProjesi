from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# >>  GITHUB'A YÜKLERKEN GÜVENLİK İÇİN API KEY KALDIRILMIŞTIR.
# >>  Projeyi çalıştırmak için lütfen tırnak işaretlerinin içine kendi API anahtarınızı yazınız.

API_KEY = "BURAYA_API_KEY_GIRINIZ" 
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def hava_durumu_getir(sehir_adi):
    
    try:
        params = {
            'q': sehir_adi,
            'appid': API_KEY,
            'lang': 'tr',
            'units': 'metric'
        }
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()
        
        return {
            "sehir": data["name"],
            "sicaklik": round(data["main"]["temp"]),
            "aciklama": data["weather"][0]["description"].capitalize(),
            "ikon": data["weather"][0]["icon"]
        }
    except Exception as err:
        print(f"Hata ({sehir_adi}): {err}")
        return None

@app.route('/', methods=['GET', 'POST'])
def ana_sayfa():
    arama_sonucu = None
    hata_mesaji = None
    populer_sehirler_verisi = []

    if API_KEY == "BURAYA_API_KEY_GIRINIZ" or not API_KEY:
        hata_mesaji = "⚠️ Uyarı: API Key eksik! Lütfen app.py dosyasını açıp geçerli bir API anahtarı giriniz."
        return render_template('index.html', hata=hata_mesaji, populer_sehirler=[])

    sabit_sehirler = ["İstanbul", "Ankara", "Bursa", "İzmir", "Antalya"]
    
    for sehir in sabit_sehirler:
        veri = hava_durumu_getir(sehir)
        if veri:
            populer_sehirler_verisi.append(veri)

    if request.method == 'POST':
        aranan_sehir = request.form.get('sehir')
        if aranan_sehir:
            sonuc = hava_durumu_getir(aranan_sehir)
            if sonuc:
                arama_sonucu = sonuc
            else:
                hata_mesaji = f"'{aranan_sehir}' bulunamadı veya bir hata oluştu."

    return render_template('index.html', 
                           arama_sonucu=arama_sonucu, 
                           hata=hata_mesaji, 
                           populer_sehirler=populer_sehirler_verisi)

if __name__ == '__main__':
    app.run(debug=True)