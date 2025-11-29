# yf_test.py
import yfinance as yf
import pandas as pd

TICKER = "AAPL"

try:
    # Télécharge les données historiques depuis le début de l'année jusqu'à aujourd'hui
    data = yf.download(TICKER, start="2024-01-01", end=pd.Timestamp.today())

    if not data.empty:
        current_price = float(data['Close'].iloc[-1])
        print(f"✅ Succès! Données téléchargées pour {TICKER}.")
        print(f"Prix de clôture le plus récent: {current_price:.2f}")
        print(f"Nombre de jours téléchargés: {len(data)}")
    else:
        print(f"⚠️ Échec: Aucune donnée trouvée pour {TICKER}.")

except Exception as e:
    print(f"❌ Erreur lors du téléchargement des données: {e}")
