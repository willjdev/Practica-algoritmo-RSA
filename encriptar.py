from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization, hashes

# Cargar clave pública
with open("public_key.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

# Leer archivo original
with open("mensaje.txt", "rb") as f: # Se cambia "mensaje.txt" por el nombre del archivo que se desea cifrar
    data = f.read()

# Cifrar datos
encrypted = public_key.encrypt(
    data,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Guardar datos cifrados
with open("mensaje.enc", "wb") as f:
    f.write(encrypted)

print("Archivo cifrado guardado como mensaje.enc")
