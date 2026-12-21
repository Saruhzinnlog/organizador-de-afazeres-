import json
from pathlib import Path


ARQUIVO_AFAZERES = Path(__file__).parent / "DADOS" / "afazeres.json"


def carregar_afazeres():
    if not ARQUIVO_AFAZERES.exists():
        return []

    with ARQUIVO_AFAZERES.open("r", encoding="utf-8") as arquivo:
        afazeres = json.load(arquivo)

    if not isinstance(afazeres, list) or not all(
        isinstance(afazer, str) for afazer in afazeres
    ):
        raise ValueError("O arquivo afazeres.json deve conter uma lista de textos.")

    return afazeres


def salvar_afazeres(afazeres):
    with ARQUIVO_AFAZERES.open("w", encoding="utf-8") as arquivo:
        json.dump(afazeres, arquivo, ensure_ascii=False, indent=2)


def listar_afazeres(afazeres):
    if not afazeres:
        print("Nenhum afazer cadastrado.")
        return

    for numero, afazer in enumerate(afazeres, start=1):
        print(f"{numero}. {afazer}")


def main():
    try:
        afazeres = carregar_afazeres()
    except (json.JSONDecodeError, OSError, ValueError) as erro:
        print(f"Não foi possível carregar os afazeres: {erro}")
        return

    historico = []

    while True:
        print("\n1 - Adicionar afazer")
        print("2 - Mostrar afazeres")
        print("3 - Remover afazer")
        print("4 - Desfazer última alteração")
        print("5 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            afazer = input("Digite o afazer: ").strip()
            if not afazer:
                print("O afazer não pode estar vazio.")
                continue

            estado_anterior = afazeres.copy()
            afazeres.append(afazer)
            try:
                salvar_afazeres(afazeres)
                historico.append(estado_anterior)
                print("Afazer salvo.")
            except OSError as erro:
                afazeres.pop()
                print(f"Não foi possível salvar os afazeres: {erro}")

        elif opcao == "2":
            listar_afazeres(afazeres)

        elif opcao == "3":
            listar_afazeres(afazeres)
            if afazeres:
                try:
                    numero = int(input("Número do afazer para remover: "))
                except (ValueError, IndexError):
                    print("Número inválido.")
                    continue

                posicao = numero - 1
                if posicao < 0 or posicao >= len(afazeres):
                    print("Número inválido.")
                    continue

                estado_anterior = afazeres.copy()
                removido = afazeres.pop(posicao)
                try:
                    salvar_afazeres(afazeres)
                    historico.append(estado_anterior)
                    print(f"Afazer removido: {removido}")
                except OSError as erro:
                    afazeres.insert(posicao, removido)
                    print(f"Não foi possível salvar os afazeres: {erro}")

        elif opcao == "4":
            if not historico:
                print("Não há alterações para desfazer.")
                continue

            estado_anterior = historico.pop()
            try:
                salvar_afazeres(estado_anterior)
                afazeres = estado_anterior
                print("Última alteração desfeita.")
            except OSError as erro:
                historico.append(estado_anterior)
                print(f"Não foi possível desfazer a alteração: {erro}")

        elif opcao == "5":
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
