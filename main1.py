# Import Path for working with files and folders
from pathlib import Path

# Import encryption and decryption functions
from safe_file_crypto import encrypt_file, decrypt_file

# Import Bitcoin RPC functions
from btc_rpc import create_payment_address, get_received

# Import time library for automatic payment checking loop
import time


# Required payment amount in BTC (regtest)
REQUIRED_AMOUNT = 10.0


def main():

    # Display program title
    print("Safe AES-GCM File Crypto (educational)")

    # Ask user which mode to run
    mode = input("Type 'encrypt' or 'decrypt': ").strip().lower()


    # ---------------- ENCRYPT MODE ----------------
    if mode == "encrypt":

        # Ask user for file path
        src = Path(input(
            "Path to file to encrypt: "
        ).strip())

        # Create output path for encrypted file
        out = Path("encrypted_output") / (src.name + ".enc")

        # Encrypt the file
        encrypt_file(src, out)

        # Print encrypted file location
        print("Encrypted to:", out.resolve())


        # Create new Bitcoin payment address using RPC
        address = create_payment_address()

        # Display payment information
        print("\n=== PAYMENT REQUIRED ===")
        print("Send:", REQUIRED_AMOUNT, "BTC")
        print("To address:", address)


        # Start waiting for payment
        print("\nWaiting for payment...")


        # Infinite loop for checking payment
        while True:

            # Check how much BTC was received
            received = get_received(address)

            print(f"Received: {received} BTC")


            # If payment was received
            if received >= REQUIRED_AMOUNT:

                print("Payment confirmed!")
                print("Demo file restored.")


                # Restore original file name
                original_name = src.name

                # Create decrypted output path
                out_dec = Path("decrypted_output") / original_name

                # Decrypt file automatically
                decrypt_file(out, out_dec)

                print("Decrypted to:", out_dec.resolve())

                # Exit loop
                break


            # Wait 10 seconds before checking again
            time.sleep(10)


    # ---------------- DECRYPT MODE ----------------
    elif mode == "decrypt":

        # Ask user for encrypted file path
        enc = Path(input(
            "Path to .enc file: "
        ).strip())

        # Ask user for payment address
        address = input(
            "Enter payment address: "
        ).strip()

        # Check received payment
        received = get_received(address)

        print(f"Received: {received} BTC")


        # If payment not enough
        if received < REQUIRED_AMOUNT:
            print("Payment required before decryption.")
            return


        # Restore original file name
        original_name = (
            enc.name[:-4]
            if enc.name.endswith(".enc")
            else (enc.name + ".decrypted")
        )

        # Create output path
        out = Path("decrypted_output") / original_name

        # Decrypt file
        decrypt_file(enc, out)

        print("Decrypted to:", out.resolve())


    # Invalid mode
    else:
        print("Unknown mode.")


# Start program
if __name__ == "__main__":
    main()