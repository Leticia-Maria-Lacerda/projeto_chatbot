import os
import time
from dotenv import load_dotenv
import openai

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def gerar_resposta_chat(historico, modelo="gpt-3.5-turbo", temp=0.7, max_resp=400, tentativas=3):
    for tentativa in range(1, tentativas + 1):
        try:
            resposta = openai.ChatCompletion.create(
                model=modelo,
                messages=historico,
                temperature=temp,
                max_tokens=max_resp,
            )
            return resposta.choices[0].message["content"]
        except Exception as erro:
            if tentativa == tentativas:
                raise
            time.sleep(1.2 * tentativa)

def criar_resumo(interacoes, tema):
    conteudo = ""
    for idx, (perg, resp) in enumerate(interacoes, 1):
        conteudo += f"{idx}. Pergunta: {perg}\nResposta: {resp}\n\n"

    prompt_resumo = (
        f"Resuma de forma clara e organizada a seguinte conversa sobre {tema}:\n\n"
        f"{conteudo}\nResumo:"
    )

    mensagens = [
        {"role": "system", "content": f"Você é um especialista em {tema}."},
        {"role": "user", "content": prompt_resumo}
    ]

    try:
        return gerar_resposta_chat(mensagens, temp=0.3, max_resp=500)
    except Exception as e:
        return f"(Resumo alternativo)\n{conteudo}\n[Erro: {e}]"

def executar_chatbot():
    tema = "Culinária"
    historico = [
        {"role": "system", "content": f"Você é um assistente especializado em {tema}."}
    ]
    registros = []

    print(f"\nChatbot sobre {tema}\nVocê pode fazer 3 perguntas.\n")
    for n in range(1, 4):
        entrada = input(f"Pergunta {n}: ").strip()
        historico.append({"role": "user", "content": entrada})

        try:
            saida = gerar_resposta_chat(historico)
        except Exception as e:
            print(f"Erro na resposta: {e}")
            return

        registros.append((entrada, saida))
        print(f"\nResposta: {saida}\n")
        historico.append({"role": "assistant", "content": saida})

    resumo_final = criar_resumo(registros, tema)
    print("\n Resumo:\n")
    print(resumo_final)

if __name__ == "__main__":
    executar_chatbot()
