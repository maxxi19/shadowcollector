import os
from pathlib import Path

def get_crypto_wallets():
    """Detectar carteras de criptomonedas"""
    wallets = {
        "detected": [],
        "total": 0
    }
    
    user_home = str(Path.home())
    
    # Carteras comunes y sus ubicaciones
    wallet_paths = {
        "Bitcoin Core": os.path.join(user_home, "AppData", "Roaming", "Bitcoin"),
        "Ethereum": os.path.join(user_home, "AppData", "Roaming", "Ethereum"),
        "Monero": os.path.join(user_home, "AppData", "Roaming", "monero"),
        "Electrum": os.path.join(user_home, "AppData", "Roaming", "Electrum"),
        "MetaMask": os.path.join(user_home, "AppData", "Roaming", "metamask"),
        "Ledger": os.path.join(user_home, "AppData", "Roaming", "Ledger"),
        "Trezor": os.path.join(user_home, "AppData", "Roaming", "Trezor"),
        "Exodus": os.path.join(user_home, "AppData", "Roaming", "Exodus"),
        "Atomic Wallet": os.path.join(user_home, "AppData", "Roaming", "atomic"),
        "Trust Wallet": os.path.join(user_home, "AppData", "Local", "TrustWallet"),
        "Phantom": os.path.join(user_home, "AppData", "Roaming", "Phantom"),
    }
    
    for wallet_name, wallet_path in wallet_paths.items():
        if os.path.exists(wallet_path):
            wallet_info = {
                "name": wallet_name,
                "path": wallet_path,
                "size": get_folder_size(wallet_path),
                "found": True
            }
            wallets["detected"].append(wallet_info)
            wallets["total"] += 1
    
    return wallets

def get_folder_size(path):
    """Calcular tamaño de una carpeta"""
    try:
        total = 0
        for dirpath, dirnames, filenames in os.walk(path):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                if os.path.exists(filepath):
                    total += os.path.getsize(filepath)
        return f"{round(total / (1024**2), 2)} MB"
    except:
        return "0 MB"

def check_crypto_exchanges():
    """Detectar acceso a exchanges de criptomonedas"""
    exchanges = {
        "browsers_history": [],
        "detected_visitors": []
    }
    
    # Lista de exchanges comunes
    exchange_domains = [
        "binance.com", "kraken.com", "huobi.com", "bitfinex.com",
        "coinbase.com", "bitstamp.com", "gemini.com", "bybit.com",
        "ftx.com", "okex.com", "kucoin.com", "upbit.com",
        "bithumb.com", "coinex.com"
    ]
    
    exchanges["monitored_domains"] = exchange_domains
    
    return exchanges

def get_wallet_summary():
    """Obtener resumen de wallets detectados"""
    return {
        "wallets": get_crypto_wallets(),
        "exchanges": check_crypto_exchanges(),
    }
