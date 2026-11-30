#!/usr/bin/env python3
"""
GORYUNOV-HAWKING UNIVERSE ENGINE (Euler-kernel v2.0)
Единый вычислительный симулятор шести контуров Вселенной:
Philosophy (W, nabla) -> Mechanics (Z_7, F_n) -> Thermodynamics (Lambda, S)
-> mc2-hv (nu, E) -> Information (bits, resonances 21/24/168/504/287).
"""

import cmath
import math
from decimal import Decimal, getcontext

getcontext().prec = 150


class WheelElement:
    """Реализация алгебраического колеса W = C U {inf, OMEGA}."""
    def __init__(self, value=0j, is_omega=False):
        self.is_omega = is_omega
        self.value = None if is_omega else complex(value)

    def __add__(self, other):
        other = other if isinstance(other, WheelElement) else WheelElement(other)
        if self.is_omega or other.is_omega:
            return WheelElement(is_omega=True)
        return WheelElement(self.value + other.value)

    def __mul__(self, other):
        other = other if isinstance(other, WheelElement) else WheelElement(other)
        if self.is_omega or other.is_omega:
            return WheelElement(is_omega=True)
        return WheelElement(self.value * other.value)

    def __repr__(self):
        if self.is_omega:
            return "Ω (0/0)"
        return f"{self.value.real:+.4f}{self.value.imag:+.4f}j"


OMEGA = WheelElement(is_omega=True)


def nabla(a, b):
    """Оператор отмены выбора (∇): факторизует бинарную дихотомию в инвариант."""
    if a == b:
        return a
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and a == -b:
        return abs(a)
    return f"∇({a} ~ {b})"


class GoryunovHawkingUniverse:
    """Ядро эволюции Вселенной Горюнова — Хокинга (без внешнего наблюдателя)."""

    LIMIT_Z7 = 7
    NODE_K21 = 21
    PERIOD_K24 = 24
    GROUP_G168 = 168      # НОК(21, 24) = |PSL(2,7)|
    MACRO_M504 = 504      # 21 * 24 = 3 * 168
    HORIZON_N = 287       # 12 * 24 - 1 (космологический предел)

    def __init__(self):
        self.j_phase = 0
        self.n_scale = 1
        self.f_prev = 0
        self.f_curr = 1
        self.total_acts = 0
        self.state_w = WheelElement(1 + 0j)

    def iota(self, j: int) -> WheelElement:
        """Орбитальная проекция iota(j) = exp(2*pi*i*j/7), iota(7) = OMEGA."""
        if j < self.LIMIT_Z7:
            angle = 2.0 * math.pi * j / self.LIMIT_Z7
            return WheelElement(cmath.exp(1j * angle))
        if j == self.LIMIT_Z7:
            return OMEGA
        raise ValueError("За пределом 7 оператор iota не определён в текущем слое.")

    def det_invariant(self) -> int:
        """Проверка квантованного сопротивления |det(M)| = |F_{n+1}F_{n-1} - F_n^2| = 1."""
        f_next = self.f_curr + self.f_prev
        raw_det = f_next * self.f_prev - (self.f_curr ** 2)
        return nabla(raw_det, -raw_det)

    def tick(self) -> dict:
        """Один элементарный такт эволюции системы."""
        self.total_acts += 1
        resonances = []

        if self.j_phase < self.LIMIT_Z7:
            self.state_w = self.iota(self.j_phase)
            self.j_phase += 1
        else:
            self.state_w = self.iota(7)
            assert (self.state_w + self.f_curr).is_omega, "Нарушена аксиома колеса!"
            self.j_phase = 0
            self.f_prev, self.f_curr = self.f_curr, self.f_prev + self.f_curr
            self.n_scale += 1
            resonances.append("Ω->T_SHIFT")

        if self.f_curr % self.NODE_K21 == 0:
            resonances.append("k_21(F_n%21==0)")
        if self.total_acts % self.PERIOD_K24 == 0:
            resonances.append("k_24(Пизано)")
        if self.total_acts % self.GROUP_G168 == 0:
            resonances.append("G_168(PSL(2,7))")
        if self.total_acts % self.MACRO_M504 == 0:
            resonances.append("M_504(Макроцикл)")
        if self.n_scale == self.HORIZON_N and self.j_phase == 0:
            resonances.append("HORIZON_N287(Λ~10^-120)")

        return self.snapshot(resonances)

    def snapshot(self, resonances=None) -> dict:
        """Срез физических величин по всем контурам на текущем шаге."""
        f_dec = Decimal(self.f_curr)
        s_holo = f_dec * f_dec
        lambda_cosmo = Decimal(1) / s_holo
        s_grid = float(s_holo.ln()) if self.f_curr > 1 else 0.0
        nu_planck = Decimal(1) / f_dec
        info_bits = s_grid / math.log(2.0)

        return {
            "act": self.total_acts,
            "n": self.n_scale,
            "j": self.j_phase,
            "F_n": self.f_curr,
            "W": repr(self.state_w),
            "det_M": self.det_invariant(),
            "Lambda": f"{lambda_cosmo:.3e}",
            "S_grid": round(s_grid, 2),
            "S_holo": f"{s_holo:.3e}",
            "nu_planck": f"{nu_planck:.3e}",
            "info_bits": round(info_bits, 2),
            "resonances": resonances or []
        }


def run_simulation():
    universe = GoryunovHawkingUniverse()
    target_acts = 287 * 8

    print("=" * 88)
    print("СИМУЛЯЦИЯ ВСЕЛЕННОЙ ГОРЮНОВА — ХОКИНГА (Euler-kernel v2.0)")
    print("=" * 88)

    for _ in range(target_acts):
        snap = universe.tick()
        is_k21_first = (snap["n"] == 8 and "Ω->T_SHIFT" in snap["resonances"])
        is_m504_first = (snap["act"] == 504)
        is_horizon = (snap["n"] == 287 and "Ω->T_SHIFT" in snap["resonances"])

        if is_k21_first or is_m504_first or is_horizon:
            res_str = ", ".join(snap["resonances"])
            print(f"Акт #{snap['act']:<4} | Масштаб n={snap['n']:<3} | W={snap['W']:<18} | |det M|={snap['det_M']}")
            print(f"   [Thermodynamics] Λ = {snap['Lambda']:<10} | S_grid = {snap['S_grid']:<6} | S_holo = {snap['S_holo']}")
            print(f"   [mc² = hν]       ν/ν_P = {snap['nu_planck']:<10} | [Information] {snap['info_bits']} бит")
            print(f"   [Резонансы]      {res_str}")
            print("-" * 88)


if __name__ == "__main__":
    run_simulation()
