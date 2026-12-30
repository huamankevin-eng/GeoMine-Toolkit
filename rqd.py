"""Estimate RQD from discontinuity frequency (Priest & Hudson, 1976).
Assumes exponentially distributed discontinuity spacing along a scanline.
Not a substitute for measured core RQD or engineering validation.
"""
import math


def estimate_rqd(discontinuities: int, length_m: float) -> float:
    if not isinstance(discontinuities, int) or discontinuities < 0:
        raise ValueError('Discontinuities must be a non-negative integer.')
    if not math.isfinite(length_m) or length_m <= 0:
        raise ValueError('Scanline length must be positive and finite.')
    x = 0.1 * discontinuities / length_m
    return 100 * math.exp(-x) * (1 + x)


if __name__ == '__main__':
    n = int(input('Number of discontinuities: '))
    length = float(input('Scanline length (m): '))
    print(f'Estimated RQD: {estimate_rqd(n, length):.2f}%')
