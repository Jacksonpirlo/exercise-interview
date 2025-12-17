# Escribe tu solución aquí
def es_palindromo(texto: str) -> bool:
    texto_limpio = "".join(
        c.lower() for c in texto if c.isalnum()
    )
    return texto_limpio == texto_limpio[::-1]


print(es_palindromo("A man, a plan, a canal: Panama"))
print(es_palindromo("Automation developer"))
