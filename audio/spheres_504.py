#!/usr/bin/env python3
"""
Spheres Music !i Planck Meander — 504-Tick Acoustic Synthesizer (Euler-kernel v2.0)
Generates a pure-Python 16-bit PCM WAV file encoding:
- Base symmetry frequency G_168 = 168 Hz (PSL(2,7) & 21/24 gear sync)
- Whole-tone gear ratio 8/7 (168 Hz <-> 192 Hz, Staccato 21 / Legato 24)
- 72 Omega = 0/0 phase resets across Z_7 orbits (504 ticks total)
"""
import math
import os
import struct
import wave

SAMPLE_RATE = 44100
F_BASE = 168.0          # |PSL(2,7)| = 168 Hz
RATIO_8_7 = 8.0 / 7.0   # Gear ratio 24/21 = 8/7
TICKS = 504             # Macro-cycle M_504 = 21 * 24 = 7 * 72
TICK_DUR = 0.04         # 504 * 0.04s = 20.16s full macro-cycle

def synthesize_spheres(out_wav="audio/spheres_504.wav"):
    os.makedirs(os.path.dirname(out_wav), exist_ok=True)
    samples_per_tick = int(SAMPLE_RATE * TICK_DUR)
    frames = bytearray()
    phase1, phase2, phase3 = 0.0, 0.0, 0.0

    for tick in range(1, TICKS + 1):
        j_z7 = tick % 7
        is_omega = (j_z7 == 0)
        is_k21 = (tick % 21 == 0)
        is_k24 = (tick % 24 == 0)
        is_g168 = (tick % 168 == 0)

        # Z_7 orbital pitch step & 8/7 gear modulation
        f1 = F_BASE * (1.0 + j_z7 / 7.0)
        f2 = F_BASE * RATIO_8_7 if is_k24 else F_BASE
        f3 = F_BASE * 2.0 if is_g168 else (F_BASE * 0.5 if is_omega else F_BASE * 1.5)

        for s in range(samples_per_tick):
            env = math.sin(math.pi * s / samples_per_tick)  # Smooth clickless envelope
            # Planck meander (square-like harmonic) + spherical sine
            meander = 1.0 if math.sin(phase1) >= 0 else -1.0
            sphere = math.sin(phase2) + 0.5 * math.sin(phase3)

            # !i invariant blend (Staccato meander + Legato sphere)
            mix = (0.35 * meander + 0.65 * sphere) * env
            if is_k21:
                mix *= 1.15
            sample = max(-32767, min(32767, int(mix * 14000)))
            frames.extend(struct.pack("<h", sample))

            phase1 += 2.0 * math.pi * f1 / SAMPLE_RATE
            phase2 += 2.0 * math.pi * f2 / SAMPLE_RATE
            phase3 += 2.0 * math.pi * f3 / SAMPLE_RATE

    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(frames)
    print(f"[SPHERES AUDIO] Synthesized {TICKS}-tick acoustic cycle: {out_wav} ({TICKS * TICK_DUR:.2f}s)")

if __name__ == "__main__":
    synthesize_spheres()
