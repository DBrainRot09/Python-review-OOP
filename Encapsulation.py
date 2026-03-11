class Vault:
    def __init__(self):
        self.__secret_code = "12345" # Private variable

my_vault = Vault()

# This will fail:
# print(my_vault.__secret_code) 

# But because of name mangling, you can technically still access it like this:
print(my_vault._Vault__secret_code) # Output: 12345