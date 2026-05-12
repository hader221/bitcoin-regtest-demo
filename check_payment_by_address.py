import subprocess

# נתיב ל-bitcoin-cli
BITCOIN_PATH = r"C:\Program Files\Bitcoin\daemon\bitcoin-cli.exe"

# שם ה-wallet שלך
WALLET = "wallet2"

# כמה צריך לשלם
REQUIRED_AMOUNT = 10.0


def get_received(address):
    command = [
        BITCOIN_PATH,
        "-regtest",
        f"-rpcwallet={WALLET}",
        "getreceivedbyaddress",
        address,
        "1"  # רק תשלומים עם לפחות אישור אחד
    ]

    result = subprocess.run(command, capture_output=True, text=True)

    if result.returncode != 0:
        print("Error:", result.stderr)
        return 0.0

    return float(result.stdout.strip())


def main():
    address = input("Enter payment address: ").strip()

    received = get_received(address)

    print(f"Received: {received} BTC")

    if received >= REQUIRED_AMOUNT:
        print(" Payment confirmed!")
    else:
        print(" Waiting for payment...")


if __name__ == "__main__":
    main()