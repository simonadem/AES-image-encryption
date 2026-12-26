from cryptography.fernet import Fernet 

with open('secret.key', 'rb') as f:
    # read the key from the file
    key = f.read()
cipher = Fernet(key)
with open('photo_encrypted.png', 'rb') as f:
    # read the encrypted data from the file
    encrypted_data = f.read()
    # decrypt the data using the key
    decrypted_data = cipher.decrypt(encrypted_data)
    # write the decrypted data to a new file
    with open('photo_decrypted.png', 'wb') as f:
        f.write(decrypted_data)