import hashlib 

def file_hash(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()

original_hash = file_hash('photo.png')
decrypted_hash = file_hash('photo_decrypted.png')

print('Original file hash', original_hash)
print('Decrypted file hash', decrypted_hash)
print('The two hashes match:', original_hash == decrypted_hash)