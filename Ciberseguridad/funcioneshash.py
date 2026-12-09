import hashlib

texto = "prueba de hash" 
hash_fijo= hashlib.sha1(texto.encode("UTF-8")).hexdigest()
print("Texto original", texto)
print("Hash sha1", hash_fijo)
hash_fijo2 = hashlib.sha256(texto.encode("UTF-8")).hexdigest()
print("Hash sha256", hash_fijo2)

with open("mcquuen.jpg", "rb") as file:
    mcquuen = file.read()
    hash_mcquuen= hashlib.sha256(mcquuen).hexdigest()
    print ("Hash SHA256 de mcquuen.jpg", hash_mcquuen)