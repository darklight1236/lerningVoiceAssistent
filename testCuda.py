import torch

# Проверяем, что CUDA доступна
print(torch.cuda.is_available())  # Должно вернуть True

# Проверяем версию CUDA, с которой собран PyTorch
print(torch.version.cuda)

# Смотрим на название нашей видеокарты
print(torch.cuda.get_device_name(0))