from cryptography.fernet import Fernet

# generates a random key for symmetric encryption
key = Fernet.generate_key()
cipher = Fernet(key)

with open('secret.key', 'wb') as f:
    # write the key to a file 
    f.write(key)
with open('photo.png', 'rb') as f:
    # read the contents of the file 
    data = f.read()
    # encrypt the data using the generated key
    encrypted = cipher.encrypt(data)
    #  write the encrypted data to a new file
    with open('photo_encrypted.png', 'wb') as f:
        f.write(encrypted)

