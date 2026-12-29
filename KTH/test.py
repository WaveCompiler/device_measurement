import time
import pyvisa

rm = pyvisa.ResourceManager()
with rm.open_resource(input("VISA address: ").strip()) as cx:
    identity = cx.query("*IDN?").strip()
    print(identity)
    if identity.split(",")[1:2] != ["CX3324A"]:
        raise SystemExit("Wrong instrument")
    cx.write(":CAL:OUTP OFF")
    cx.write(":CAL:SOUR:FUNC:MODE VOLT")
    cx.write(":CAL:SOUR:FUNC DC")
    cx.write(":CAL:SOUR:VOLT 3")
    error = cx.query(":SYST:ERR?")
    if int(error.split(",")[0]) or float(cx.query(":CAL:SOUR:VOLT?")) != 3:
        raise SystemExit("Check voltage setup: " + error)
    try:
        cx.write(":CAL:OUTP ON")
        print("AUX OUT enabled (1 = yes):", cx.query(":CAL:OUTP?").strip())
        time.sleep(1)
    finally:
        cx.write(":CAL:OUTP OFF")
        print("AUX OUT enabled (0 = off):", cx.query(":CAL:OUTP?").strip())