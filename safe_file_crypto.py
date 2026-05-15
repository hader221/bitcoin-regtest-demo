# Import os for random byte generation
import os

# Import Path for file handling
from pathlib import Path

# Import AES-GCM encryption class
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


# Path to AES encryption key file
KEY_FILE = Path("dev_only.key")

# Standard nonce size for AES-GCM
NONCE_SIZE = 12


def load_or_create_key() -> bytes:
    """
    Load existing AES-256 key from file
    or create a new one if it does not exist.
    """

    # Check if key file already exists
    if KEY_FILE.exists():

        # Read key bytes from file
        key = KEY_FILE.read_bytes()

        # Validate AES-256 key length
        if len(key) != 32:
            raise ValueError(
                "Key file exists but has invalid length. "
                "Expected 32 bytes (AES-256)."
            )

        return key

    # Generate new AES-256 key
    key = AESGCM.generate_key(bit_length=256)

    # Save key to file
    KEY_FILE.write_bytes(key)

    return key


def encrypt_file(input_path: Path, output_path: Path) -> None:
    """
    Encrypt a single file using AES-GCM.
    Does NOT modify the original file.
    """

    # Validate input file
    if not input_path.exists() or not input_path.is_file():
        raise FileNotFoundError(
            f"Input file not found: {input_path}"
        )

    # Load or create AES encryption key
    key = load_or_create_key()

    # Create AES-GCM object
    aesgcm = AESGCM(key)

    # Read original file content
    plaintext = input_path.read_bytes()

    # Generate random nonce
    nonce = os.urandom(NONCE_SIZE)

    # Encrypt plaintext using AES-GCM
    ciphertext = aesgcm.encrypt(
        nonce,
        plaintext,
        None
    )

    # Create output folder if needed
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save encrypted file
    # File format:
    # [nonce][ciphertext]
    output_path.write_bytes(
        nonce + ciphertext
    )


def decrypt_file(enc_path: Path, output_path: Path) -> None:
    """
    Decrypt AES-GCM encrypted file.
    """

    # Validate encrypted file
    if not enc_path.exists() or not enc_path.is_file():
        raise FileNotFoundError(
            f"Encrypted file not found: {enc_path}"
        )

    # Make sure key file exists
    if not KEY_FILE.exists():
        raise FileNotFoundError(
            "Missing dev_only.key. "
            "Cannot decrypt without the key."
        )

    # Read AES key
    key = KEY_FILE.read_bytes()

    # Validate AES-256 key length
    if len(key) != 32:
        raise ValueError(
            "Invalid key length. "
            "Expected 32 bytes (AES-256)."
        )

    # Read encrypted file content
    data = enc_path.read_bytes()

    # Validate minimum encrypted file size
    if len(data) <= NONCE_SIZE:
        raise ValueError(
            "Encrypted file is too short "
            "to contain nonce + ciphertext."
        )

    # Extract nonce from file
    nonce = data[:NONCE_SIZE]

    # Extract encrypted content
    ciphertext = data[NONCE_SIZE:]

    # Create AES-GCM object
    aesgcm = AESGCM(key)

    # Decrypt encrypted content
    plaintext = aesgcm.decrypt(
        nonce,
        ciphertext,
        None
    )

    # Create output folder if needed
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save restored file
    output_path.write_bytes(
        plaintext
    )