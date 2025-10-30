import torch
import sounddevice as sd
import os

# ПРЕДЗАГРУЗКА ПРИ СТАРТЕ ПРОГРАММЫ
device = torch.device('cuda')
model = torch.package.PackageImporter('model.pt').load_pickle("tts_models", "model")
model.to(device)

# ПРОГРЕВ
model.apply_tts(text="warmup", speaker='baya', sample_rate=48000)

def instant_speak(text):
    """Мгновенная озвучка - 1-2 секунды"""
    audio = model.apply_tts(text=text, speaker='baya', sample_rate=48000)
    sd.play(audio, 48000)
    sd.wait()

# Использование
instant_speak("Теперь это работает быстро!")