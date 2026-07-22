AMBIENTE: str = "Ambiente Inicial"
HOST: str = "localhost"
PORTA: int = 5432


def exibir_configuracao() -> None:
    print(f"Ambiente: {AMBIENTE}")
    print(f"Host: {HOST}")
    print(f"Porta: {PORTA}")


if __name__ == "__main__":
    exibir_configuracao()