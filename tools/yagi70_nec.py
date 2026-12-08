#!/usr/bin/env python3
# NEC-2 check of the 70 cm Yagi in tools/yagi70.py (free space, 3 mm rod, non-metallic boom).
# Needs PyNEC (pip install PyNEC); only used to verify the design, not to draw it.
import sys

import numpy as np
import PyNEC as nec

sys.argv = sys.argv[:1] + ["/dev/null", "/dev/null"]
from yagi70 import ELEMENTS  # noqa: E402


def model(f_mhz, radius=0.0015, scale=1.0):
    c = nec.nec_context()
    g = c.get_geometry()
    for i, (_, l, x) in enumerate(ELEMENTS):
        l, x = l * scale / 1000, x / 1000
        g.wire(i + 1, 21, x, 0, -l / 2, x, 0, l / 2, radius, 1, 1)
    c.geometry_complete(0)
    c.gn_card(-1, 0, 0, 0, 0, 0, 0, 0)
    c.ex_card(0, 2, 11, 0, 1, 0, 0, 0, 0, 0)          # source at the centre of the driven element
    c.fr_card(0, 1, f_mhz, 0)
    c.rp_card(0, 1, 37, 0, 5, 0, 0, 90, 0, 0, 5, 0, 0)  # horizontal plane, 0-180 deg
    z = c.get_input_parameters(0).get_impedance()[0]
    gain = np.array(c.get_radiation_pattern(0).get_gain()).flatten()
    return z, gain[0], gain[0] - gain[-1]


def swr(z, z0=50):
    g = abs((z - z0) / (z + z0))
    return (1 + g) / (1 - g)


if __name__ == "__main__":
    print("MHz     Z (ohm)          SWR   gain dBi  F/B dB")
    for f in (430, 433, 436, 439.65, 443, 446, 450):
        z, g, fb = model(f)
        print(f"{f:<7} {z.real:5.1f} {z.imag:+6.1f}j   {swr(z):4.2f}  {g:6.2f}   {fb:5.1f}")
