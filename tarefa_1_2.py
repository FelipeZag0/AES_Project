#!/usr/bin/env python3
# Requer: py -m pip install pycryptodome

from Crypto.Cipher import AES
from Crypto.Util import Counter
from Crypto.Util.Padding import pad
import os
import binascii

# ---------- CONFIGURAÇÃO (editar apenas se quiser) ----------
KEY_HEX = "33A18467DB4AF474B051523A73DDA955"   # chave fornecida (hex)
PLAINTEXT = "Felipe Zago"                    # texto claro (UTF-8) — seu nome completo
# ------------------------------------------------------------

def main():
    key = bytes.fromhex(KEY_HEX)
    pt_bytes = PLAINTEXT.encode('utf-8')

    # PKCS#7 padding para 16 bytes (o enunciado exige PKCS#7 apesar de CTR não precisar)
    padded = pad(pt_bytes, AES.block_size)

    # Gera IV (counter) aleatório de 16 bytes (128 bits)
    iv = os.urandom(16)
    iv_int = int.from_bytes(iv, byteorder='big')

    # Cria contador de 128 bits (big-endian)
    ctr = Counter.new(128, initial_value=iv_int, little_endian=False)

    # Inicializa AES-CTR e cifra
    cipher = AES.new(key, AES.MODE_CTR, counter=ctr)
    ciphertext = cipher.encrypt(padded)

    # Formata saída em HEX maiúsculo
    iv_hex = iv.hex().upper()
    ct_hex = ciphertext.hex().upper()
    padded_hex = padded.hex().upper()

    print("Chave (HEX):", KEY_HEX.upper())
    print("Texto claro (UTF-8):", PLAINTEXT)
    print("Padded (HEX):", padded_hex)
    print("IV (counter) (HEX):", iv_hex)
    print("Texto cifrado (HEX):", ct_hex)

if __name__ == "__main__":
    main()
