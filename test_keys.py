from crypto.dilithium_module import DilithiumModule

d = DilithiumModule()

pk1, sk1 = d.generate_keys()

pk2, sk2 = d.generate_keys()

print(pk1 == pk2)
print(sk1 == sk2)

print(len(pk1))
print(len(sk1))
