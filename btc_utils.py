import subprocess

BITCOIN_PATH = r"C:\Program Files\Bitcoin\daemon\bitcoin-cli.exe"
WALLET = "wallet2"

def create_payment_address():
    command = [
        BITCOIN_PATH,
        "-regtest",
        f"-rpcwallet={WALLET}",
        "getnewaddress"
    ]

    result = subprocess.run(command, capture_output=True, text=True)

    if result.returncode != 0:
        print("Error:", result.stderr)
        return None

    return result.stdout.strip()

if __name__ == "__main__":
    address = create_payment_address()
    amount = 10.0

    print("=== PAYMENT REQUIRED ===")
    print("Send:", amount, "BTC")
    print("To address:", address)