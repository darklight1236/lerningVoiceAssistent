import speech_recognition as sr


def numbers_to_words(text):
    """Преобразует цифры в текстовое представление"""
    number_words = {
        '0': 'ноль', '1': 'один', '2': 'два', '3': 'три', '4': 'четыре',
        '5': 'пять', '6': 'шесть', '7': 'семь', '8': 'восемь', '9': 'девять'
    }

    result = []
    for char in text:
        if char in number_words:
            result.append(number_words[char])
        else:
            result.append(char)

    return ''.join(result)


# Использование
r = sr.Recognizer()

with sr.Microphone() as source:
    print("Говорите...")
    audio = r.listen(source)

try:
    text = r.recognize_google(audio, language="ru-RU")
    processed_text = numbers_to_words(text)
    print(f"Распознано: {processed_text}")

except sr.UnknownValueError:
    print("Не удалось распознать речь")
except sr.RequestError as e:
    print(f"Ошибка сервиса: {e}")