# OSMS

<img width="2400" height="400" alt="image" src="https://github.com/user-attachments/assets/4a7bd0c9-6588-42ae-830d-d97a4c587c7d" />

Учебный репозиторий по основам систем мобильной связи (ОСМС). Работы написаны на Python, C++ и MATLAB и охватывают дискретизацию, квантование, спектральный анализ, расчёт радиопокрытия, синхронизацию по последовательностям Голда, обнаружение ошибок (CRC) и сквозное моделирование цифрового тракта передачи (РГР).

## Что есть в проекте

- исследование дискретизации гармонического сигнала и влияния частоты дискретизации;
- сравнение спектров и оценка ошибки квантования для разной разрядности АЦП;
- анализ WAV-файла во временной и частотной областях;
- прореживание аудиосигнала и сравнение спектров до и после обработки;
- генерация простого музыкального фрагмента;
- добавление постоянного смещения к аудиосигналу;
- оценка MAPL, радиуса соты и количества базовых станций для заданной площади;
- **ЛР № 4:** генерация последовательностей Голда (C++ и MATLAB), проверка свойств баланса, цикличности и корреляции (АКФ/ВКФ);
- **ЛР № 5:** вычисление контрольной суммы CRC на C++ для пакетов длиной 31 и 250 бит и массовая проверка одиночных битовых ошибок;
- **РГР:** сквозной цифровой тракт передачи, синхронизации и приёма (ASCII $\to$ CRC $\to$ преамбула Голда $\to$ апсемплинг $\to$ АБГШ $\to$ коррелятор $\to$ декодирование) и спектральный анализ.

## Структура репозитория

```text
.
├── data/
│   └── audio/
│       ├── input.wav              # исходная аудиозапись
│       └── audacity_project.aup3  # проект Audacity
├── labs/
│   ├── lab01_sampling_quantization.py
│   ├── lab01_audio_analysis.py
│   ├── lab01_audio_generation.py
│   ├── lab01_audio_offset.py
│   ├── lab02_radio_coverage.py    # расчёт радиопокрытия
│   ├── lab03/                     # ЛР № 4: последовательности Голда (C++ / MATLAB)
│   │   ├── task1.cpp
│   │   └── lab03.m
│   └── lab04/                     # ЛР № 5: CRC и проверка ошибок (C++)
│       ├── main.cpp
│       └── main250.cpp
├── outputs/
│   ├── audio/                     # сохранённые аудиофайлы
│   ├── figures/                   # готовые графики и скриншоты
│   └── reports/                   # отчёты по лабораторным работам (PDF)
├── rgr.py                         # РГР: сквозной цифровой тракт и спектры
├── requirements.txt
└── README.md
```

## Скрипты и программы

| Файл                                                                         | Назначение                                                               |
| ---------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| [`labs/lab01_sampling_quantization.py`](labs/lab01_sampling_quantization.py) | Дискретизация гармонического сигнала, расчёт спектра и квантование       |
| [`labs/lab01_audio_analysis.py`](labs/lab01_audio_analysis.py)               | Анализ WAV-файла, ручное ДПФ/БПФ и прореживание сигнала                  |
| [`labs/lab01_audio_generation.py`](labs/lab01_audio_generation.py)           | Генерация и воспроизведение музыкального фрагмента                       |
| [`labs/lab01_audio_offset.py`](labs/lab01_audio_offset.py)                   | Добавление постоянного смещения и сохранение нового WAV-файла            |
| [`labs/lab02_radio_coverage.py`](labs/lab02_radio_coverage.py)               | Расчёт потерь сигнала по моделям COST 231 и радиуса покрытия             |
| [`labs/lab03/task1.cpp`](labs/lab03/task1.cpp)                               | ЛР № 4: генерация последовательностей Голда, АКФ, ВКФ и проверка свойств |
| [`labs/lab03/lab03.m`](labs/lab03/lab03.m)                                   | ЛР № 4: вычисление и построение корреляций в MATLAB                      |
| [`labs/lab04/main.cpp`](labs/lab04/main.cpp)                                 | ЛР № 5: вычисление и проверка CRC для пакета длиной 31 бит               |
| [`labs/lab04/main250.cpp`](labs/lab04/main250.cpp)                           | ЛР № 5: тестирование обнаружения одиночных ошибок для 250 бит            |
| [`rgr.py`](rgr.py)                                                           | РГР: моделирование тракта передачи/приёма, синхронизация, CRC и спектры  |

## Установка

Нужен Python 3. Для установки библиотек выполните команды из корня репозитория:

```bash
python -m venv venv
source venv/bin/activate       # Linux/macOS
# venv\Scripts\activate        # Windows
python -m pip install -r requirements.txt
```

В проекте используются `numpy`, `scipy`, `matplotlib` и `sounddevice`. Для воспроизведения звука через `sounddevice` также может понадобиться установленная в системе библиотека PortAudio.

## Запуск

Все команды нужно выполнять из корня репозитория:

```bash
python labs/lab01_sampling_quantization.py
python labs/lab01_audio_analysis.py
python labs/lab01_audio_generation.py
python labs/lab01_audio_offset.py
python labs/lab02_radio_coverage.py
python rgr.py
```

Для программ на C++ (ЛР № 4 и № 5):

```bash
g++ -std=c++17 labs/lab03/task1.cpp -o task1 && ./task1
g++ -std=c++17 labs/lab04/main.cpp -o main && ./main
g++ -std=c++17 labs/lab04/main250.cpp -o main250 && ./main250
```

Графики открываются в окнах Matplotlib. Скрипт `lab01_audio_offset.py` дополнительно сохраняет обработанный файл в [`outputs/audio/offset.wav`](outputs/audio/offset.wav).

## Результаты

Готовые изображения находятся в каталоге [`outputs/figures/`](outputs/figures/), а PDF-отчёты — в [`outputs/reports/`](outputs/reports/):

- [`lab01_sampling.png`](outputs/figures/lab01_sampling.png) — сравнение исходного и дискретных сигналов;
- [`lab01_spectrum.png`](outputs/figures/lab01_spectrum.png) — спектральный анализ;
- [`lab01_quantization.png`](outputs/figures/lab01_quantization.png) — влияние разрядности квантования;
- [`lab01_waveform.png`](outputs/figures/lab01_waveform.png) — временная форма аудиосигнала;
- [`lab01_downsampling.png`](outputs/figures/lab01_downsampling.png) — результат прореживания;
- [`lab02_pathloss.png`](outputs/figures/lab02_pathloss.png) — потери сигнала в зависимости от расстояния;
- [`lab03_akf.png`](outputs/figures/lab03_akf.png), [`lab03_vkf.png`](outputs/figures/lab03_vkf.png), [`lab03_correlation.png`](outputs/figures/lab03_correlation.png) — корреляционные свойства последовательностей Голда (ЛР № 4);
- [`lab04_error_detection.png`](outputs/figures/lab04_error_detection.png) — статистика обнаружения одиночных битовых ошибок CRC (ЛР № 5).

Основные исходные данные для аудио находятся в `data/audio/input.wav`.
