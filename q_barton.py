"""Calculate the Q rock mass classification index (Barton et al., 1974).
Input ratings must be selected using the applicable Q-system guidance.
This calculator does not prescribe ground support.
"""
import math


def calculate_q(rqd: float, jn: float, jr: float, ja: float, jw: float, srf: float) -> float:
    values = (rqd, jn, jr, ja, jw, srf)
    if not all(math.isfinite(v) for v in values):
        raise ValueError('All inputs must be finite.')
    if not 0 <= rqd <= 100 or min(jn, jr, ja, jw, srf) <= 0:
        raise ValueError('RQD must be 0–100; other ratings must be positive.')
    return (max(10, rqd) / jn) * (jr / ja) * (jw / srf)


if __name__ == '__main__':
    ratings = [float(input(f'{name}: ')) for name in ('RQD (%)', 'Jn', 'Jr', 'Ja', 'Jw', 'SRF')]
    print(f'Q index: {calculate_q(*ratings):.4f}')
