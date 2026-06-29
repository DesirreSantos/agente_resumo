from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()


#### Testando a chamada API e Funcionamento do agente de Resumo de Notícias




#### Criando uma funcao que retorna a resposta do agente após o teste
####
#### A funcao se chama: resumir_noticias que recebe como parametro a entrada do usuario 
### (input_usuario), ja testado,  retorna a resposta do agente (response.output_text)
###
###

def resumir_noticias(input_usuario):

    response = client.responses.create(
        prompt={
            "id": "pmpt_6a3ebef93ba48194978476ea1d24b7bf0b4c5a80fb7e6805",
            "version": "1"
        },

        input=input_usuario,

        text={
            "format": {
                "type": "text"
            }
        },

        max_output_tokens=1258,
        store=True
    )

    return response.output_text


## Código de teste — só roda se executar este arquivo diretamente
## NÃO roda quando importado pelo app.py
if __name__ == "__main__":
    texto_usuario = """
Resuma cada notícia separadamente.

=== NOTÍCIA 1 ===
Japão x Suécia: veja memes do empate que definiu o próximo adversário do Brasil
Com o empate, Japão vai enfrentar o Brasil no próximo jogo, que deve ocorrer no Estádio de Houston, nos EUA, na segunda-feira (29).
Por Redação g1

25/06/2026 21h58  Atualizado há 18 horas

Memes Japão x Suécia — Foto: Reprodução / X
Memes Japão x Suécia — Foto: Reprodução / X


A seleção do Japão empatou contra a Suécia pela última rodada da fase de grupos da Copa do Mundo de 2026. Com o resultado, a equipe nipônica será a adversária do Brasil no primeiro jogo do mata-mata — e a internet, como de costume, reagiu com memes....

=== NOTÍCIA 2 ===
Google libera mudança de endereços do Gmail no Brasil; veja como fazer
Usuários que escolherem um novo endereço ainda terão direito sobre endereço antigo, que também poderá ser usado para acessar a conta.
Por Redação g1 — São Paulo

26/06/2026 03h00  Atualizado há uma hora

Gmail e outros serviços do Google apresentaram instabilidade — Foto: Stephen Phillips via Unsplash
Gmail e outros serviços do Google apresentaram instabilidade — Foto: Stephen Phillips via Unsplash


O Google começou a permitir no Brasil as mudanças em endereços do Gmail (o que fica antes de "@gmail.com"). A novidade tinha sido liberada em abril para usuários nos Estados Unidos.

A opção de mudar endereços chega mais de 20 anos após o Google criar seu serviço de e-mail e foi comemorada pelo CEO da empresa, Sundar Pichai. "2004 foi um bom ano, mas seu endereço do Gmail não precisa ficar preso a ele", escreveu o executivo, em abril.

🗒️ Tem alguma sugestão de reportagem? Mande para o g1
Usuários que mudarem de endereço no Gmail usarão a nova versão para fazer login em serviços como Google Fotos e Google Drive, caso a conta também seja usada para usar essas ferramentas.


Outra opção oferecida pelo Google é alterar como o seu nome é exibido para pessoas que veem seus e-mails. Esse recurso está disponível há mais tempo e pode ser alterado no Gmail (saiba mais abaixo).

Veja os vídeos que estão em alta no g1
Veja os vídeos que estão em alta no g1

Como mudar seu endereço no Gmail
Para conferir se você pode mudar seu endereço do Gmail, acesse myaccount.google.com/google-account-email pelo computador e faça o login, se não estiver conectado.

Em testes do g1, a página apresentou o botão "Alterar e-mail da Conta do Google". Basta clicar sobre ele, digitar o novo endereço no campo "Nome de usuário" e selecionar "Mudar o e-mail".
Durante a mudança, é preciso inserir um endereço que ainda não é usado por ninguém. E, se ela não estiver disponível para você, o Google informará que ainda "não é possível mudar essa configuração para sua conta"....

=== NOTÍCIA 3 ===
Terremoto na Venezuela: como celulares conseguiram alertar usuários antes dos tremores
Sistema usa acelerômetro para monitorar vibrações fora do comum e enviar notificações, mas intervalo pode ser curto. Tremores deixaram mais de 180 mortos e 1.500 feridos.
Por Victor Hugo Silva, g1 — São Paulo

25/06/2026 17h35  Atualizado há 9 horas

Vídeo mostra momento em que prédio desabou na Venezuela
Vídeo mostra momento em que prédio desabou na Venezuela


Algumas pessoas na Venezuela receberam alertas de tremores pelo celular antes de dois terremotos atingirem o norte do país na última quarta-feira (24). O abalo deixou mais de 180 mortos e 1.500 feridos.

As notificações foram enviadas pelo recurso de alertas antecipados de terremotos disponível no Android, sistema operacional do Google.

🗒️ Tem alguma sugestão de reportagem? Envie para o g1
A venezuelana Jessie Figueira disse ao g1 que recebeu um alerta cerca de 30 segundos antes de sentir o tremor.

"Terremoto próximo: você poderá sentir tremores. A magnitude inicial estimada é de 6,2 a cerca de 357 quilômetros de distância", indicou um dos alertas compartilhados nas redes sociais.


Android enviou alerta momentos antes de terremotos na Venezuela — Foto: Reprodução
Android enviou alerta momentos antes de terremotos na Venezuela — Foto: Reprodução

O Google explica que usa os próprios celulares Android para monitorar tremores ao redor do planeta.

"Essa abordagem usa os mais de 2 bilhões de smartphones Android em uso no mundo como mini-sismômetros, criando a maior rede de detecção de terremotos do planeta", diz a empresa em seu site.
A empresa que, desde 2021, identificou mais de 18 mil tremores com esse mecanismo. Cerca de 2 mil terremotos tiveram intensidade suficiente para o envio dos alertas e levaram a 790 milhões de alertas nos dispositivos dos usuários.

Como o Android identifica terremotos
O sistema usa o acelerômetro do celular, sensor que mede a vibração e a aceleração dos aparelhos – é o mesmo que gira a tela automaticamente quando o dispositivo é virado de lado. Registros fora do padrão indicam que um lugar pode ter sido atingido por um terremoto.
...
"""

    resultado = resumir_noticias(texto_usuario)

    print(resultado)