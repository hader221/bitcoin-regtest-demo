import os
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KEY_FILE = Path("dev_only.key")  # זמני ללמידה (אח"כ אפשר להעביר ל-Credential Manager)
NONCE_SIZE = 12  # AES-GCM standard


def load_or_create_key() -> bytes:
    """Load key from file or create a new AES-256 key."""
    if KEY_FILE.exists():
        key = KEY_FILE.read_bytes()
        if len(key) != 32:
            raise ValueError("Key file exists but has invalid length. Expected 32 bytes (AES-256).")
        return key

    key = AESGCM.generate_key(bit_length=256)  # 32 bytes
    KEY_FILE.write_bytes(key)
    return key


def encrypt_file(input_path: Path, output_path: Path) -> None:
    """Encrypt ONE file into output_path. Does NOT modify the original."""
    if not input_path.exists() or not input_path.is_file():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    key = load_or_create_key()
    aesgcm = AESGCM(key)

    plaintext = input_path.read_bytes()
    nonce = os.urandom(NONCE_SIZE)

    ciphertext = aesgcm.encrypt(nonce, plaintext, None)

    # פורמט קובץ: [nonce (12 bytes)] + [ciphertext]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(nonce + ciphertext)


def decrypt_file(enc_path: Path, output_path: Path) -> None:
    """Decrypt ONE .enc file into output_path. Does NOT delete the .enc."""
    if not enc_path.exists() or not enc_path.is_file():
        raise FileNotFoundError(f"Encrypted file not found: {enc_path}")
    if not KEY_FILE.exists():
        raise FileNotFoundError("Missing dev_only.key. Can't decrypt without the key.")

    key = KEY_FILE.read_bytes()
    if len(key) != 32:
        raise ValueError("Invalid key length. Expected 32 bytes (AES-256).")

    data = enc_path.read_bytes()
    if len(data) <= NONCE_SIZE:
        raise ValueError("Encrypted file is too short to contain nonce + ciphertext.")

    nonce = data[:NONCE_SIZE]
    ciphertext = data[NONCE_SIZE:]

    aesgcm = AESGCM(key)
    plaintext = aesgcm.decrypt(nonce, ciphertext, None)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(plaintext)