# keygen_rsa.py
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from pathlib import Path

def main():
    key_size = 4096

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=key_size,
    )
    public_key = private_key.public_key()

    # Save private key
    priv_bytes = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),  # or use a password if you want
    )
    Path("private_key.pem").write_bytes(priv_bytes)

    # Save public key
    pub_bytes = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    Path("public_key.pem").write_bytes(pub_bytes)

    print("[+] Generated private_key.pem and public_key.pem")

if __name__ == "__main__":
    main()
