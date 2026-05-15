# Import tkinter for GUI window
import tkinter as tk

# Import file dialog window
from tkinter import filedialog

# Import Path for file handling
from pathlib import Path

# Import threading for background payment checking
import threading

# Import time library for waiting loop
import time


# Import encryption functions
from safe_file_crypto import encrypt_file, decrypt_file

# Import Bitcoin RPC functions
from btc_rpc import create_payment_address, get_received


# Required payment amount in BTC
REQUIRED_AMOUNT = 10.0


# Global variables
selected_file = None
encrypted_file = None
payment_address = None


def choose_file():

    # Access global variable
    global selected_file

    # Open file selection window
    file_path = filedialog.askopenfilename(
        initialdir="simulation_files",
        title="Choose demo file"
    )

    # If user selected a file
    if file_path:

        # Save selected file path
        selected_file = Path(file_path)

        # Update GUI labels
        file_label.config(
            text=f"Selected file: {selected_file.name}"
        )

        status_label.config(
            text="File selected."
        )


def encrypt_demo():

    # Access global variables
    global encrypted_file, payment_address

    # Make sure file was selected
    if selected_file is None:

        status_label.config(
            text="Please choose a file first."
        )

        return

    # Create encrypted file path
    encrypted_file = Path(
        "encrypted_output"
    ) / (selected_file.name + ".enc")

    # Encrypt selected file
    encrypt_file(selected_file, encrypted_file)

    # Create new Bitcoin payment address
    payment_address = create_payment_address()
    print("PAYMENT_ADDRESS=", payment_address)

    # Display payment information
    address_label.config(
        text=f"Payment address:\n{payment_address}"
    )

    amount_label.config(
        text=f"Required amount: {REQUIRED_AMOUNT} BTC"
    )

    status_label.config(
        text="Encrypted. Waiting for payment..."
    )

    # Start payment checking thread
    threading.Thread(
        target=wait_for_payment,
        daemon=True
    ).start()


def wait_for_payment():

    # Infinite payment checking loop
    while True:

        # Check received BTC amount
        received = get_received(payment_address)

        # Update payment status
        status_label.config(
            text=f"Waiting for payment... Received: {received} BTC"
        )

        # If payment was received
        if received >= REQUIRED_AMOUNT:

            # Restore encrypted file
            restore_file()

            break

        # Wait 10 seconds before checking again
        time.sleep(10)


def restore_file():

    # Create restored file output path
    output_path = selected_file

    # Decrypt encrypted file
    decrypt_file(encrypted_file, output_path)

    encrypted_file.unlink()

    # Update GUI status
    status_label.config(
        text=f"Payment confirmed! Restored: {output_path}"
    )


# Create main GUI window
root = tk.Tk()

# Set window title
root.title("Educational Crypto Payment Demo")

# Set window size
root.geometry("600x400")


# Title label
title_label = tk.Label(
    root,
    text="AES-GCM + Bitcoin RPC Demo",
    font=("Arial", 18)
)

title_label.pack(pady=15)


# File selection button
choose_button = tk.Button(
    root,
    text="Choose File",
    command=choose_file,
    width=25
)

choose_button.pack(pady=5)


# Selected file label
file_label = tk.Label(
    root,
    text="No file selected"
)

file_label.pack(pady=5)


# Encrypt button
encrypt_button = tk.Button(
    root,
    text="Encrypt and Create Payment",
    command=encrypt_demo,
    width=25
)

encrypt_button.pack(pady=10)


# Payment amount label
amount_label = tk.Label(
    root,
    text=""
)

amount_label.pack(pady=5)


# Payment address label
address_label = tk.Label(
    root,
    text="",
    wraplength=500
)

address_label.pack(pady=10)


# Status label
status_label = tk.Label(
    root,
    text="Ready",
    wraplength=500
)

status_label.pack(pady=20)


# Start GUI event loop
root.mainloop()