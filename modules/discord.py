import os

def get_discord_info():
    paths = [
        os.path.join(os.getenv('APPDATA'), 'discord', 'Local Storage', 'leveldb'),
        os.path.join(os.getenv('APPDATA'), 'discordcanary', 'Local Storage', 'leveldb'),
    ]
    for path in paths:
        if os.path.exists(path):
            return "Discord encontrado (posible token en leveldb)"
    return "Discord no encontrado"