from PySpice.Spice.Netlist import Circuit
from PySpice.Unit import u_V, u_Ohm

if __name__ == '__main__':

    c = Circuit('My circuit')
    c.gnd                       # → '0'  (this is always node 0)
    print(c)