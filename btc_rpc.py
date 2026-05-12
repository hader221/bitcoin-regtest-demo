# Import requests library for HTTP communication
import requests

# Import json for JSON formatting
import json


# RPC authentication details
RPC_USER = "user"
RPC_PASSWORD = "password"

# Bitcoin Core RPC server URL
RPC_URL = "http://127.0.0.1:18443/wallet/wallet2"


def rpc_call(method, params=None):

    # If no parameters were sent, create empty list
    if params is None:
        params = []

    # JSON-RPC request payload
    payload = {
        "jsonrpc": "1.0",
        "id": "python",
        "method": method,
        "params": params
    }

    # Send HTTP POST request to Bitcoin Core
    response = requests.post(
        RPC_URL,
        auth=(RPC_USER, RPC_PASSWORD),
        headers={"content-type": "application/json"},
        data=json.dumps(payload)
    )

    # Convert server response to JSON
    result = response.json()

    # Check if RPC returned an error
    if result.get("error"):
        print("RPC Error:", result["error"])
        return None

    # Return RPC result
    return result["result"]


def create_payment_address():

    # Create new Bitcoin address
    return rpc_call("getnewaddress")


def get_received(address, min_confirmations=1):

    # Check how much BTC was received by address
    result = rpc_call(
        "getreceivedbyaddress",
        [address, min_confirmations]
    )

    if result is None:
        return 0.0

    return float(result)


# Run test when file is executed directly
if __name__ == "__main__":

    address = create_payment_address()

    print("New address:", address)