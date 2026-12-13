import math
from prefixed import Float


# Input parameters
v_in = 5
v_out = 22.7
i_out_max = 25e-3
v_d = 0.3
n = 0.8 # 80 %
L = 10e-6
r1 = 680e3
desired_ripple = 0.01 # 1 %

I_LIM = 400e-3
FS_MAX = 1e6

co_esr = 10e-3


# Peak current
i_pk = I_LIM + (v_in / L) * 100e-9
print(f"I_pk: {Float(i_pk):.3h}A")


# Maximum switching frequency
fs_max = (v_in * (v_out - v_in) / (i_pk * L * v_out))
print(f"fs_max: {Float(fs_max):.3h}Hz")
if fs_max > FS_MAX:
    raise ValueError("Select a larger inductor: maximum switching frequency exceeded")

# Switching frequency at maximum load
fs_load = (2 * i_out_max * (v_out - v_in + v_d) / (i_pk ** 2 * L))
print(f"fs_load: {Float(fs_load):.3h}Hz")


# Maximum output load current
i_load_max = (n * i_pk ** 2 * L * fs_max / (2 * (v_out - v_in)))
print(f"i_load_max: {Float(i_load_max):.3h}A")
if i_load_max < i_out_max:
    raise ValueError("Inductor needs to be sized for DCM operation")


# Feedforward capacitor
c_ff = 1 / (2 * math.pi * (fs_load / 20) * r1)
print(f"Feedforward cap: {Float(c_ff):.3h}F")

# Output capacitor
delta_vo = v_out * desired_ripple
c_o = (i_out_max * ((1 / fs_load) - ((i_pk * L) / (v_out + v_d - v_in)))) / (delta_vo - i_pk * co_esr)

print(f"Output ripple target: {Float(delta_vo):.3h}V")
print(f"Minimum output capacitor: {Float(c_o):.3h}F")
