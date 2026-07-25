import time

def obter_banco_dados():
    # Estrutura contendo os textos e perguntas para ambos os idiomas
    return {
        "PT": {
            "boas_vindas": "⚡ BEM-VINDO AO QUIZ DE PYTHON! ⚡",
            "pergunta": "Pergunta",
            "solicitar_resposta": "Sua resposta (A, B, C ou D): ",
            "invalido": "❌ Opção inválida. Por favor, escolha A, B, C ou D.",
            "correto": "✅ Correto!\n",
            "errado": "❌ Errado! A resposta correta era {}.\n",
            "fim_jogo": "🎉 FIM DE JOGO! 🎉",
            "pontuacao_final": "Sua pontuação final: {}/{} ({:.1f}%)",
            "jogar_de_novo": "Deseja jogar novamente? (sim/nao): ",
            "opcoes_saida": ['sim', 's'],
            "despedida": "\nObrigado por jogar! Até a próxima. 👋",
            "perguntas": [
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
                }
            ]
        },
        "EN": {
            "boas_vindas": "⚡ WELCOME TO THE PYTHON QUIZ! ⚡",
            "pergunta": "Question",
            "solicitar_resposta": "Your answer (A, B, C, or D): ",
            "invalido": "❌ Invalid choice. Please choose A, B, C, or D.",
            "correto": "✅ Correct!\n",
            "errado": "❌ Wrong! The correct answer was {}.\n",
            "fim_jogo": "🎉 GAME OVER! 🎉",
            "pontuacao_final": "Your final score: {}/{} ({:.1f}%)",
            "jogar_de_novo": "Do you want to play again? (yes/no): ",
            "opcoes_saida": ['yes', 'y'],
            "despedida": "\nThanks for playing! Goodbye. 👋",
            "perguntas": [
                {
                    "pergunta": "Which programming language shares its name with a snake?",
                    "opcoes": ["A) Anaconda", "B) Python", "C) Cobra", "D) Viper"],
                    "resposta": "B"
                },
                {
                    "pergunta": "What is the correct file extension for Python files?",
                    "opcoes": ["A) .pyt", "B) .pt", "C) .py", "D) .python"],
                    "resposta": "C"
                },
                {
                    "pergunta": "How do you start a comment line in Python?",
                    "opcoes": ["A) //", "B) /*", "C) #", "D) <!--"],
                    "resposta": "C"
                }
            ]
        }
    }

def escolher_idioma():
    print("====================================")
    print("🌐 CHOOSE YOUR LANGUAGE / ESCOLHA SEU IDIOMA")
    print("====================================")
    print("1 - English (EN)")
    print("2 - Português (PT)")
    
    escolha = input("Opção/Option (1 ou 2): ").strip()
    while escolha not in ["1", "2"]:
        print("❌ Invalid option / Opção inválida.")
        escolha = input("Opção/Option (1 ou 2): ").strip()
    
    return "EN" if escolha == "1" else "PT"

def executar_quiz(idioma, textos):
    score = 0
    dados_idioma = textos[idioma]
    
    print("\n====================================")
    print(dados_idioma["boas_vindas"])
    print("====================================\n")
    time.sleep(1)

    # Loop pelas perguntas do idioma selecionado
    for indice, item in enumerate(dados_idioma["perguntas"], start=1):
        print(f"{dados_idioma['pergunta']} {indice}: {item['pergunta']}")
        for opcao in item['opcoes']:
            print(opcao)
        
        palpite = input(dados_idioma["solicitar_resposta"]).strip().upper()
        
        while palpite not in ["A", "B", "C", "D"]:
            print(dados_idioma["invalido"])
            palpite = input(dados_idioma["solicitar_resposta"]).strip().upper()

        if palpite == item['resposta']:
            print(dados_idioma["correto"])
            score += 1
        else:
            print(dados_idioma["errado"].format(item['resposta']))
        
        time.sleep(0.5)

    # Resumo final
    total_perguntas = len(dados_idioma["perguntas"])
    porcentagem = (score / total_perguntas) * 100
    print("====================================")
    print(dados_idioma["fim_jogo"])
    print(dados_idioma["pontuacao_final"].format(score, total_perguntas, porcentagem))
    print("====================================")

def main():
    textos = obter_banco_dados()
    idioma_atual = escolher_idioma()
    
    while True:
        executar_quiz(idioma_atual, textos)
        
        # Pergunta de repetição baseada no idioma escolhido
        dados_idioma = textos[idioma_atual]
        jogar_novamente = input(dados_idioma["jogar_de_novo"]).strip().lower()
        
        if jogar_novamente not in dados_idioma["opcoes_saida"]:
            print(dados_idioma["despedida"])
            break

if __name__ == "__main__":
    main()
