import subprocess

BITCOIN_PATH = r"C:\Program Files\Bitcoin\daemon\bitcoin-cli.exe"

def check_transaction(txid):
    command = [
        BITCOIN_PATH,
        "-regtest",
        "-rpcwallet=wallet2",
        "gettransaction",
        txid
    ]




    result = subprocess.run(command, capture_output=True, text=True)

    if result.returncode != 0:
        print("Error:", result.stderr)
        return

    data = result.stdout

    if '"confirmations": 0' in data:
        print("❌ Transaction not confirmed yet")

    elif '"confirmations":' in data:
        print("✅ Transaction confirmed!")

    else:
        print("❓ Unknown status")

# תחליף פה את ה-TXID שלך
txid = "72517205324abd651c0ec46cfa14d4d201b7591ddebd10ad4e9523d551c1b9c0"
check_transaction(txid)