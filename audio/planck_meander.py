#!/usr/bin/env python3
"""
PLANCK MEANDER & SPHERES MUSIC GENERATOR (Euler-kernel v2.0)
Генератор акустической проекции Вселенной Горюнова — Хокинга:
- Базовая частота: 168 Гц (НОК(21, 24) = |PSL(2,7)|)
- Звукоряд: 7-ступенная симметрия Z_7 (f_j = 168 * 2^(j/7))
- Сингулярность Omega (j=7): фазовый сброс и тишина (0/0)
- Текстура: Меандр Staccato-21 (дискретные импульсы) + Сферы Legato-24 (плавная гармоника)
"""

import math
import os
import struct
import subprocess
import wave

SAMPLE_RATE = 44100
BASE_FREQ = 168.0       # G_168: фундаментальная частота синхронизации
STEP_DURATION = 0.18    # Длительность одного фазового шага (сек)
FIB_SCALES = [1, 1, 2, 3, 5, 8, 13, 21]  # Масштабная сетка до узла k_21 = 21


def render_planck_meander(filename="audio/planck_meander.wav"):
    frames = bytearray()
    total_steps = len(FIB_SCALES) * 8  # 8 слоёв Фибоначчи * 8 тактов (7 вращений + 1 Omega)

    for step in range(total_steps):
        scale_idx = step // 8
        j_phase = step % 8
        fib_val = FIB_SCALES[scale_idx]

        # Коэффициент масштабного сдвига (октавная/золотая модуляция от F_n)
        scale_mult = 1.0 + (math.log(fib_val + 1) / math.log(22)) * 0.5

        n_samples = int(SAMPLE_RATE * STEP_DURATION)

        for i in range(n_samples):
            t = i / SAMPLE_RATE
            norm_t = i / n_samples  # Нормированное время внутри такта (0..1)

            if j_phase == 7:
                # --- СИНГУЛЯРНОСТЬ OMEGA: iota(7) = 0/0 ---
                # Абсолютное поглощение сигнала (тишина сброса фазы)
                sample_val = 0.0
            else:
                # --- ОРБИТА Z_7: поворот на 2*pi*j / 7 ---
                freq_z7 = BASE_FREQ * (2.0 ** (j_phase / 7.0)) * scale_mult

                # 1. LEGATO-24 (Сферы): плавная синусоидальная несущая (24 гармоники)
                legato_wave = math.sin(2.0 * math.pi * freq_z7 * t)
                # Плавная огибающая
                legato_env = math.sin(math.pi * norm_t) ** 0.5

                # 2. STACCATO-21 (Меандр): бинарный прямоугольный сигнал (+1 / -1)
                raw_sin = math.sin(2.0 * math.pi * (freq_z7 * 2.0) * t)
                meander_wave = 1.0 if raw_sin >= 0.0 else -1.0

                # Импульсная модуляция (21 дискретный строб на цикл)
                gate_phase = (norm_t * 21.0) % 1.0
                staccato_env = 1.0 if gate_phase < 0.45 else 0.0

                # Смешивание контуров (60% Legato-сферы + 40% Staccato-меандр)
                sample_val = 0.55 * (legato_wave * legato_env) + 0.25 * (meander_wave * staccato_env)

            # Квантование в 16-битный PCM (-32767..32767)
            pcm_int = max(-32767, min(32767, int(sample_val * 32767)))
            frames.extend(struct.pack("<h", pcm_int))

    with wave.open(filename, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(SAMPLE_RATE)
        wav_file.writeframes(frames)

    duration_sec = total_steps * STEP_DURATION
    print(f"[OK] Сгенерирован файл: {filename} ({duration_sec:.2f} сек, 44.1 kHz, 16-bit PCM)")
    print(f"[INFO] Базовая частота: {BASE_FREQ} Гц | Звукоряд: Z_7 (7-EDO) | Узел финала: F_8 = 21")


if __name__ == "__main__":
    out_path = "audio/planck_meander.wav"
    render_planck_meander(out_path)
    # Автоматическое проигрывание на macOS (если доступна утилита afplay)
    if os.path.exists("/usr/bin/afplay"):
        print("[PLAY] Воспроизведение через macOS afplay...")
        subprocess.run(["/usr/bin/afplay", out_path])
