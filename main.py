import time

def executar_quiz():
    # Banco de dados com perguntas, opções e as respostas corretas
    dados_quiz = [
        {
            "pergunta": "Qual linguagem de programação tem o nome de uma serpente?",
            "opcoes": ["A) Anaconda", "B) Python", "C) Cobra", "D) Viper"],
            "resposta": "B"
        },
        {
            "pergunta": "Qual é a extensão correta para arquivos Python?",
            "opcoes": ["A) .pyt", "B) .pt", "C) .py", "D) .python"],
            "resposta": "C"
        },
        {
            "pergunta": "Como você inicia uma linha de comentário em Python?",
            "opcoes": ["A) //", "B) /*", "C) #", "D) <!--"],
            "resposta": "C"
        },
        {
            "pergunta": "Qual tipo de dado é usado para armazenar vários itens em uma única variável mutável?",
            "opcoes": ["A) Tupla (Tuple)", "B) Texto (String)", "C) Inteiro (Integer)", "D) Lista (List)"],
            "resposta": "D"
        }
    ]

    score = 0
    print("====================================")
    print("⚡ BEM-VINDO AO QUIZ DE PYTHON! ⚡")
    print("====================================\n")
    time.sleep(1)

    # Loop para percorrer cada pergunta do dicionário
    for indice, item in enumerate(dados_quiz, start=1):
        print(f"Pergunta {indice}: {item['pergunta']}")
        for opcao in item['opcoes']:
            print(opcao)
        
        # Captura e formatação da resposta do usuário
        palpite = input("Sua resposta (A, B, C ou D): ").strip().upper()
        
        # Validação para garantir que a opção existe
        while palpite not in ["A", "B", "C", "D"]:
            print("❌ Opção inválida. Por favor, escolha A, B, C ou D.")
            palpite = input("Sua resposta: ").strip().upper()

        # Verificação do acerto e soma dos pontos
        if palpite == item['resposta']:
            print("✅ Correto!\n")
            score += 1
        else:
            print(f"❌ Errado! A resposta correta era {item['resposta']}.\n")
        
        time.sleep(0.5)

    # Resumo da pontuação final
    total_perguntas = len(dados_quiz)
    porcentagem = (score / total_perguntas) * 100
    print("====================================")
    print("🎉 FIM DE JOGO! 🎉")
    print(f"Sua pontuação final: {score}/{total_perguntas} ({porcentagem:.1f}%)")
    print("====================================")

def main():
    while True:
        executar_quiz()
        # Pergunta se o usuário quer jogar novamente
        jogar_novamente = input("Deseja jogar novamente? (sim/nao): ").strip().lower()
        if jogar_novamente not in ['sim', 's']:
            print("\nObrigado por jogar! Até a próxima. 👋")
            break

if __name__ == "__main__":
    main()
