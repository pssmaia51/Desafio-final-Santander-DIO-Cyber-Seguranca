import hashlib
import hmac
import os
import sqlite3
from contextlib import closing


ALGORITMO_HASH = "pbkdf2_sha256"
ITERACOES_ATUAIS = 600_000
ITERACOES_LEGADAS = 200_000
ITERACOES_MAXIMAS = 1_000_000
TAMANHO_SALT = 16
TAMANHO_HASH = 32


def gerar_hash_senha(senha: str) -> str:
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha precisa ser uma string não vazia.")

    salt = os.urandom(TAMANHO_SALT)
    derivado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERACOES_ATUAIS,
        dklen=TAMANHO_HASH,
    )
    return f"{ALGORITMO_HASH}${ITERACOES_ATUAIS}${salt.hex()}${derivado.hex()}"


def verificar_senha(senha: str, hash_armazenado: str) -> bool:
    if not isinstance(senha, str) or not senha:
        return False
    if not isinstance(hash_armazenado, str) or not hash_armazenado:
        return False

    partes = hash_armazenado.split("$")
    if len(partes) == 4:
        algoritmo, iteracoes_texto, salt_hex, hash_hex = partes
        if algoritmo != ALGORITMO_HASH:
            return False
        try:
            iteracoes = int(iteracoes_texto)
        except ValueError:
            return False
        if not ITERACOES_LEGADAS <= iteracoes <= ITERACOES_MAXIMAS:
            return False
    elif len(partes) == 2:
        # Compatibilidade temporária com hashes antigos sem metadados.
        salt_hex, hash_hex = partes
        iteracoes = ITERACOES_LEGADAS
    else:
        return False

    try:
        salt = bytes.fromhex(salt_hex)
        hash_esperado = bytes.fromhex(hash_hex)
        senha_bytes = senha.encode("utf-8")
    except (ValueError, UnicodeError):
        return False

    if len(salt) != TAMANHO_SALT or len(hash_esperado) != TAMANHO_HASH:
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha_bytes, salt, iteracoes, dklen=TAMANHO_HASH
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)





def fazer_login(usuario: str, senha: str) -> str:
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    usuario_limpo = usuario.strip()
    if not usuario_limpo or not senha:
        return "Acesso Negado."

    try:
        with closing(sqlite3.connect("banco_de_dados.db", timeout=5.0)) as conexao:
            linha = conexao.execute(
                "SELECT password_hash FROM usuarios WHERE username = ? LIMIT 1",
                (usuario_limpo,),
            ).fetchone()
    except sqlite3.Error:
        return "Acesso Negado."

    if linha and verificar_senha(senha, linha[0]):
        return "Acesso Permitido!"

    return "Acesso Negado."