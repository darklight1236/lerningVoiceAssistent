import torch
import sounddevice as sd
import os

# Базовая настройка
device = torch.device('cuda')
torch.set_num_threads(8)

local_file = 'model.pt'
if not os.path.isfile(local_file):
    torch.hub.download_url_to_file('https://models.silero.ai/models/tts/ru/v5_ru.pt', local_file)

model = torch.package.PackageImporter(local_file).load_pickle("tts_models", "model")
model.to(device)

# Функция для озвучки любого текста
def VAspeak(text, speaker='baya'):
    audio = model.apply_tts(text=text, speaker=speaker, sample_rate=48000)
    sd.play(audio, 48000)
    sd.wait()

# Использование
VAspeak("напиши следующие цифры сто сорок три")