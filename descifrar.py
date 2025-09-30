from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization, hashes

# Cargar clave privada
with open("private_key.pem", "rb") as f:
    private_key = serialization.load_pem_private_key(f.read(), password=None)

# Leer archivo cifrado
with open("mensaje.enc", "rb") as f:
    encrypted_data = f.read()

# Descifrar
decrypted = private_key.decrypt(
    encrypted_data,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Guardar archivo descifrado
with open("mensaje_out.txt", "wb") as f:
    f.write(decrypted)

print("Archivo descifrado guardado como mensaje_out.txt")
