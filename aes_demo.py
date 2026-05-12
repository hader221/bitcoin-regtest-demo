import os
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
print("Working directory:", Path().resolve())
SIM_DIR = Path("simulation_files")

def main():
    # 1) לבחור קובץ ראשון בתיקייה
    files = [p for p in SIM_DIR.iterdir() if p.is_file()]
    if not files:
        print("אין קבצים בתיקיית simulation_files")
        return

    src = files[0]
    data = src.read_bytes()
    print("קורא קובץ:", src.name)

    # 2) ליצור מפתח + nonce
    key = AESGCM.generate_key(bit_length=256)
    aesgcm = AESGCM(key)
    nonce = os.urandom(12)

    # 3) להצפין
    encrypted = aesgcm.encrypt(nonce, data, None)

    # 4) לשמור לקובץ חדש (לא נוגעים במקור)
    out = SIM_DIR / (src.name + ".enc")
    print("נתיב מלא:", out.resolve())
    out.write_bytes(encrypted)

    print("נוצר קובץ מוצפן:", out.name)
    print("הערה: כדי לפענח צריך לשמור key + nonce (נעשה בשלב הבא)")

if __name__ == "__main__":
    main()