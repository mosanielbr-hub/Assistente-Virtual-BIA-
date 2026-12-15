# Arquitetura da BIA

## Implementacao publicada

A versao publicada e a aplicacao Python para Windows que estava na pasta original. O codigo-fonte completo esta dividido em tres arquivos compactados: main_source.part01, main_source.part02 e main_source.part03. O inicializador main.py concatena as partes, restaura main_source.py e executa a aplicacao. O corpo da aplicacao preserva o modulo principal original.

## Fluxo textual

1. A mensagem chega pelo terminal ou pela rota HTTP /comando.
2. O roteador local tenta reconhecer comandos frequentes sem consumir tokens.
3. Solicitações mais flexiveis seguem para processar_mensagem.
4. selecionar_tools_para_mensagem reduz a lista de ferramentas enviada a Groq conforme o assunto.
5. A Groq responde ou solicita uma chamada estruturada de ferramenta.
6. executar_tool encaminha a chamada para a funcao Python correspondente.
7. O resultado e resumido e devolvido ao usuario.

## Memoria e agenda

- memoria.json guarda fatos que o usuario pede para salvar, consultar ou esquecer.
- lembretes_temporizadores.json armazena lembretes e temporizadores.
- Uma thread verifica a agenda enquanto o processo esta ativo.
- A gravacao JSON usa substituicao atomica para reduzir o risco de corrupcao.

## Automacao do Windows

- pyautogui: teclado, mouse e atalhos.
- pywinauto: enumeracao e interacao com janelas e controles.
- webbrowser: abertura de URLs.
- subprocess: inicializacao de programas e PowerShell usado pelo TTS.

As acoes sao funcoes registradas no catalogo TOOLS; a IA nao recebe um terminal irrestrito.

## Voz na versao atual

A rota /voz roda no Windows: recebe PCM mono 16 kHz/16 bits, calcula energia e descarta silencio, transcreve com Faster-Whisper local, verifica a palavra de ativacao, processa a solicitacao, sintetiza a resposta com Windows SAPI/System.Speech e devolve PCM stereo 16 kHz/16 bits.

## Arquitetura-alvo ESP32-S3

```text
Microfone / alto-falante
          |
          v
       ESP32-S3
  +---------------------+
  | Captura e reproducao|
  | Historico e prompt  |
  | Identificacao de    |
  | intencoes/tarefas   |
  | Cliente HTTPS Groq  |
  | Orquestracao de     |
  | ferramentas         |
  +----------+----------+
             | comandos autenticados na LAN
             v
     Agente Windows leve
  +---------------------+
  | Lista permitida de  |
  | acoes desktop       |
  | Mouse/teclado       |
  | Janelas e programas |
  | Navegador/WhatsApp  |
  +---------------------+
```

### Responsabilidades previstas

**ESP32-S3:** manter prompt, historico, identificacao de tarefas e cliente HTTPS/REST da Groq; decidir quando uma solicitacao exige uma acao no computador; orquestrar ferramentas e resposta por audio.

**Agente Windows:** iniciar em segundo plano, expor uma API local autenticada, executar somente acoes permitidas, validar argumentos e devolver resultados estruturados. Nao hospeda o modelo de linguagem.

### Limite atual

A migracao ainda nao foi implementada neste snapshot. O repositorio nao contem firmware MicroPython para ESP32-S3 nem o agente Windows separado. O codigo publicado e a base funcional e referencia das ferramentas existentes.
