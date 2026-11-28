import sys
import tkinter as tk
import secrets
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from tkinter import filedialog
def encryption():
    confirmation = input("Are you sure you want to encrypt? Y/N:  ").strip().lower()
    if confirmation == 'y':
        hexKey = secrets.token_hex(32)
        print("Here is the key, DON'T lose it (it's also copied to your clipboard): ", hexKey)
        window.clipboard_clear()
        window.clipboard_append(hexKey)
        nonce = os.urandom(12)
        textToEncrypt = textBox.get("1.0", "end-1c").encode("utf-8")
        cipher = AESGCM(bytes.fromhex(hexKey))
        encryptedText = (
            nonce + cipher.encrypt(nonce, textToEncrypt, None)
        ).hex()
        textBox.delete("1.0", "end")
        textBox.insert("1.0", encryptedText)
    elif confirmation == 'n':
        print('Encryption stopped')
    else:
        print('Invalid option, encryption stopped.')
def decryption():
    try:
        key = input("Paste your hex key from encryption:   ").strip()
        textToDecrypt = textBox.get("1.0","end-1c").encode('utf-8')
        raw = bytes.fromhex(textToDecrypt)
        cipher = AESGCM(bytes.fromhex(key))
        decryptedText = cipher.decrypt(raw[:12], raw[12:], None).decode("utf-8")
        textBox.delete("1.0", "end")
        textBox.insert("1.0", decryptedText)
    except:
        print('Something went wrong.')
def saveFile():
    contents = textBox.get("1.0", "end-1c")
    with open(fileName, 'w') as file:
        file.write(contents)
    print(f'Saved {fileName}')
def undo():
    try:
        textBox.edit_undo()
    except:
        print('It looks like there\'s nothing to undo.')
def closing():
    window.destroy()
    options()
def edit():
    global fileName, window, textBox
    try:
        window.destroy()
    except:
        pass
    window = tk.Tk()
    window.protocol("WM_DELETE_WINDOW", closing)
    window.withdraw()
    fileName = filedialog.askopenfilename(
        title = "Select a file to edit",
        filetypes=[("All Files", "*.*"), ("Text Files", "*.txt"), ("Python Files", "*.py"), ("HTML Files", "*.html")]
    )
    with open(fileName, 'r') as file:
        oldContent = file.read()
    window.deiconify()
    window.bind("<Control-s>", lambda event: saveFile())
    window.bind("<Control-z>", lambda event: undo())
    saveButton = tk.Button(window, text="Save",command=saveFile)
    saveButton.pack(side="left", anchor = 'ne')
    undoButton = tk.Button(window, text="Undo", command = undo)
    undoButton.pack(side="left", anchor = 'ne')
    encryptButton = tk.Button(window, text='Encrypt', command = encryption)
    encryptButton.pack(side='left', anchor = 'ne')
    decryptButton = tk.Button(window, text='Decrypt', command = decryption)
    decryptButton.pack(side='left', anchor = 'ne')
    openButton = tk.Button(window, text='Open', command = edit)
    openButton.pack(side='left', anchor = 'ne')
    window.title(f"PyPad - open: {fileName}")
    window.geometry("600x400")
    textBox = tk.Text(window, undo = True)
    textBox.insert('1.0',oldContent)
    textBox.pack(expand=True, fill="both")
    window.mainloop()

def options():
    global fileName, window, textBox
    option = input('New, or edit, or exit:  ').strip().lower()
    if option == 'new':
        fileName = input('Add filename with extension (supports html, python, ect):  ')
        if "." not in fileName:
                print('Please use a valid extension')
                fileName = input('Add filename with extension (supports html, python, ect):  ')
        print(f"Making {fileName}:")
        try:
            with open(fileName, 'r') as file:
                contents = file.read()
                print('This file already exists. Edit it instead. Program crashing...')
                return
        except FileNotFoundError:
            pass
        window = tk.Tk()
        window.protocol("WM_DELETE_WINDOW", closing)
        window.bind("<Control-s>", lambda event: saveFile())
        window.bind("<Control-z>", lambda event: undo())
        saveButton = tk.Button(window, text="Save",command=saveFile)
        saveButton.pack(side="left", anchor = 'ne')
        undoButton = tk.Button(window, text="Undo", command = undo)
        undoButton.pack(side="left", anchor = 'ne')
        encryptButton = tk.Button(window, text='Encrypt', command = encryption)
        encryptButton.pack(side='left', anchor = 'ne')
        decryptButton = tk.Button(window, text='Decrypt', command = decryption)
        decryptButton.pack(side='left', anchor = 'ne')
        openButton = tk.Button(window, text='Open', command = edit)
        openButton.pack(side='left', anchor = 'ne')
        window.title(f"PyPad - open: {fileName}")
        window.geometry("600x400")
        textBox = tk.Text(window, undo=True)
        textBox.pack(expand=True, fill="both")
        window.mainloop()
    elif option == 'edit':
        edit()
        options()
    elif option == 'exit':
        sys.exit()

    else: 
        print('Invalid Option.')
        options()
print('Welcome to PyPad!')
options()