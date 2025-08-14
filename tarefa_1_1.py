#!/usr/bin/env python3
# Requer: py -m pip install pycryptodome

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import sys

# ---------- DADOS (fornecidos) ----------
key_hex = "240B31B44A27BEC5062B3A74C63271A4"
ct_hex  = "EF794476D605765572683CE849FBD4555CE8EC1382019662E277F31B8035E285787C1DA9D2CC5B3441F5CB900C41BA70902A932209C3966B83FB4387ABBC95E0"
iv_hex  = "C4AB0DF3D808D72AAADBC68206483B18"
# ----------------------------------------

def main():
    key = bytes.fromhex(key_hex)
    iv = bytes.fromhex(iv_hex)
    ciphertext = bytes.fromhex(ct_hex)

    # Inicializa AES-CBC
    cipher = AES.new(key, AES.MODE_CBC, iv)

    # Decifra (retorna bytes com padding)
    plaintext_padded = cipher.decrypt(ciphertext)

    # Tentar remover padding PKCS#7 — se falhar, encerrar com diagnóstico
    try:
        plaintext = unpad(plaintext_padded, AES.block_size)
    except ValueError as e:
        sys.exit(f"Erro de padding: {e}\nPadded (HEX): {plaintext_padded.hex().upper()}")

    # Converter para UTF-8 (strict)
    try:
        plaintext_utf8 = plaintext.decode('utf-8', errors='strict')
    except UnicodeDecodeError as e:
        sys.exit(f"Erro de decodificação UTF-8: {e}\nPlaintext bytes (HEX): {plaintext.hex().upper()}")

    # Saída
    print("Texto claro:", plaintext_utf8)
    print("\n--- Debug (HEX) ---")
    print("Padded (HEX):", plaintext_padded.hex().upper())
    print("Unpadded (HEX):", plaintext.hex().upper())

if __name__ == "__main__":
    main()
