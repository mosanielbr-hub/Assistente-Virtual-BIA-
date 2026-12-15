# BIA — Assistente Virtual

A **BIA** é um assistente virtual em Python para Windows, com interpretação de linguagem natural, identificação de tarefas, ferramentas de automação, memória persistente e integração de voz com um dispositivo ESP32.

O projeto utiliza a API da **Groq** para inferência de IA. Portanto, o modelo de linguagem é executado na nuvem; o computador Windows executa as automações e, na versão atual, também processa a voz.

> **Estado do projeto:** este repositório publica a implementação Windows que estava na pasta original. A migração do núcleo da BIA para o ESP32-S3 e a separação do executor Windows em um agente leve são etapas planejadas, não funcionalidades já concluídas neste código.

## Funcionalidades atuais

- **Interpretação de solicitações:** roteamento local para comandos conhecidos e uso da Groq para interpretar pedidos mais complexos.
- **Ferramentas de IA:** chamadas estruturadas de funções para transformar solicitações em ações concretas.
- **Automação do Windows:** abrir, localizar, focar e fechar janelas; iniciar aplicativos e controlar mídia e volume.
- **Navegador:** abrir sites, pesquisar no Google e YouTube e localizar, selecionar ou fechar abas compatíveis do Chrome/Edge.
- **WhatsApp Web:** localizar conversas, preparar mensagens e enviar somente após confirmação explícita.
- **Memória persistente:** salvar, consultar e esquecer informações solicitadas pelo usuário.
- **Lembretes e temporizadores:** armazenamento local e verificação em segundo plano enquanto a BIA está em execução.
- **Voz com ESP32:** API HTTP para receber áudio PCM, transcrever com Faster-Whisper, processar a solicitação e devolver áudio sintetizado pelo Windows.

As funções disponíveis dependem do Windows, dos aplicativos instalados, das permissões e das configurações locais.

## Arquitetura atual

```text
Usuário
  │
  ├── Texto ─────────────────────────────────────────────┐
  │                                                      │
  └── ESP32 / microfone → HTTP /voz → Windows            │
                              │                          │
                              ▼                          ▼
                     Faster-Whisper local        Roteador de comandos
                              │                   e identificação de tarefas
                              └──────────┬───────────────┘
                                         │
                              Comando local ou Groq
                                         │
                                         ▼
                               Ferramentas da BIA
                                         │
                            Automação do Windows / Web
                                         │
                    Texto de resposta + TTS SAPI do Windows
                                         │
                              PCM → ESP32 → alto-falante
```

### Componentes principais

| Arquivo/componente | Responsabilidade |
|---|---|
| `main.py` | Inicializador: expande o código-fonte e inicia a aplicação. |
| `main_source.part01`, `main_source.part02`, `main_source.part03` | Três partes do código-fonte completo, compactadas para armazenamento. |
| `restore_source.py` | Expande o código para `main_source.py`, para leitura ou edição. |
| `pack_source.py` | Recompacta `main_source.py` depois de alterações. |
| `requirements.txt` | Dependências Python do projeto. |
| `.env` | Credenciais e parâmetros locais. Deve ser criado pelo usuário e nunca enviado ao Git. |
| `config_usuario.json` | Contatos, projetos GitHub e atalhos web personalizados. Deve ser criado pelo usuário e nunca enviado ao Git. |
| `memoria.json` | Memória persistente gerada durante o uso. Criado automaticamente. |
| `lembretes_temporizadores.json` | Lembretes e temporizadores persistentes. Criado automaticamente. |

Os arquivos pessoais e de execução são ignorados pelo `.gitignore`. O repositório contém apenas modelos de configuração sem dados pessoais.

Por privacidade, os contatos, apelidos, atalhos de sites e projetos particulares da instalação original foram removidos. A configuração começa vazia: cada pessoa precisa cadastrar seus próprios contatos, repositórios, URLs, chave Groq e token do dispositivo.

## Requisitos

- Windows 10 ou Windows 11.
- Python 3.10 ou 3.11 recomendado.
- Uma chave de API da Groq.
- Conexão com a internet para chamadas à Groq e para o primeiro download do modelo Faster-Whisper.
- Chrome ou Edge para as automações de navegador.
- WhatsApp Web autenticado no navegador para usar as funções de mensagens.
- Microfone e alto-falante conectados ao ESP32, caso utilize a interface de voz.

O reconhecimento de fala Faster-Whisper roda no Windows, não no ESP32. O TTS atual utiliza o mecanismo SAPI/System.Speech do Windows.

## Instalação no Windows

### 1. Clonar o repositório

```powershell
git clone https://github.com/mosanielbr-hub/Assistente-Virtual-BIA-.git
cd Assistente-Virtual-BIA-
```

### 2. Criar e ativar um ambiente virtual

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

Se o PowerShell bloquear a ativação do ambiente virtual, consulte a política de execução do seu Windows ou ative o ambiente pelo Prompt de Comando:

```bat
.venv\Scripts\activate.bat
```

### 3. Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

### 4. Configurar as credenciais

Copie `.env.example` para `.env` e preencha os valores da sua própria conta:

```powershell
Copy-Item .env.example .env
```

- `GROQ_API_KEY`: chave de API criada na conta Groq de quem está instalando.
- `BIA_DEVICE_TOKEN`: token secreto compartilhado entre o ESP32 e o servidor Windows. Gere um token novo para cada instalação:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Copie o resultado para `BIA_DEVICE_TOKEN` no `.env` e configure o mesmo valor no cliente ESP32.

As demais opções já possuem valores padrão documentados no `.env.example`.

### 5. Configurar os dados pessoais

Copie o modelo de configuração:

```powershell
Copy-Item config_usuario.example.json config_usuario.json
```

Edite `config_usuario.json` com **os dados da sua própria instalação**. Não use os contatos, projetos, URLs ou credenciais de outra pessoa.

Exemplo de estrutura:

```json
{
  "github_projects": {
    "apelido do projeto": "seu-usuario/repositorio"
  },
  "whatsapp_contacts": {
    "apelido do contato": "Nome exato do contato no WhatsApp"
  },
  "web_shortcuts": {
    "meu portal": {
      "url": "https://exemplo.com/",
      "title": "Meu Portal"
    }
  }
}
```

Consulte `docs/CONFIGURACAO.md` para os detalhes e regras de preenchimento.

### 6. Iniciar a BIA

```powershell
python main.py
```

O inicializador concatena as três partes compactadas e restaura `main_source.py` na primeira execução e inicia o terminal interativo e o servidor Flask na porta `5000`. Na primeira utilização de voz, o Faster-Whisper pode baixar o modelo configurado e levar algum tempo para inicializar.

### Consultar ou editar o código-fonte

O código-fonte completo está em `main_source.part01`, `main_source.part02` e `main_source.part03`. Para restaurar a versão legível:

```powershell
python restore_source.py
```

Edite `main_source.py`. Depois, atualize as três partes compactadas que ficam versionadas:

```powershell
python -m py_compile main_source.py
python pack_source.py
git add main_source.part01 main_source.part02 main_source.part03 main.py pack_source.py restore_source.py
git commit -m "Atualiza o código da BIA"
```

`main.py` é o inicializador e executa automaticamente o código restaurado. `main_source.py` é um arquivo gerado localmente e fica fora do Git.

## API local e integração com ESP32

O servidor Flask atual disponibiliza estas rotas:

| Rota | Método | Função |
|---|---|---|
| `/status` | `GET` | Retorna o estado básico do serviço e o modelo configurado. |
| `/comando` | `POST` | Recebe uma solicitação textual em JSON e executa o fluxo normal da BIA. |
| `/voz` | `POST` | Recebe áudio PCM, transcreve, processa a solicitação e devolve áudio PCM. |
| `/voz/teste` | `GET` | Devolve um tom de teste de 440 Hz. |

As rotas `/comando`, `/voz` e `/voz/teste` exigem o cabeçalho `X-BIA-Token`, cujo valor deve corresponder a `BIA_DEVICE_TOKEN` no `.env`.

### Contrato de áudio da rota `/voz`

- Entrada: `application/octet-stream`.
- Áudio mono, PCM signed 16-bit little-endian, 16.000 Hz.
- Duração aceita: de 1 a 10 segundos.
- Saída: PCM signed 16-bit little-endian, estéreo, 16.000 Hz, sem cabeçalho WAV.
- Silêncio ou ausência de transcrição pode resultar em HTTP `204`.

A implementação do cliente MicroPython para ESP32-S3 ainda não está incluída nesta versão do repositório. O contrato de comunicação e o plano de migração estão em `docs/ESP32-S3.md`.

## Segurança e privacidade

1. **Nunca publique `.env`, `config_usuario.json`, `memoria.json`, `lembretes_temporizadores.json` ou arquivos de áudio de diagnóstico.** Eles podem conter credenciais, contatos, URLs privadas, conversas ou dados pessoais.
2. Não coloque sua chave Groq ou seu token do dispositivo em código-fonte, README, prints ou commits.
3. Gere seu próprio `BIA_DEVICE_TOKEN`; não reutilize o token de outra pessoa.
4. O servidor escuta na rede (`0.0.0.0`) para permitir acesso pelo ESP32. Use apenas em uma rede local confiável, mantenha o Firewall do Windows ativo e **não faça encaminhamento da porta 5000 no roteador para a internet**.
5. A comunicação HTTP local não oferece criptografia TLS. Não use em Wi-Fi público ou rede não confiável.
6. As automações de mouse, teclado, janelas e WhatsApp atuam na sessão real do Windows. Revise o que a BIA está fazendo e mantenha a confirmação obrigatória antes de enviar mensagens.

Mais detalhes: `docs/SEGURANCA.md`.

## Próximas etapas do desenvolvimento

- Separar o executor de automações do Windows em um agente leve, iniciado em segundo plano.
- Migrar para o ESP32-S3 o prompt, histórico, identificação de intenções/tarefas e cliente Groq via HTTPS.
- Definir um protocolo autenticado de comandos entre o ESP32-S3 e o agente Windows.
- Manter no Windows somente as funções que dependem do sistema operacional e dos aplicativos instalados.
- Validar captura I2S, reprodução I2S, latência, memória e estabilidade no hardware final.

O objetivo é manter a BIA como um único assistente: o ESP32-S3 será o núcleo embarcado e o Windows executará somente as ações que exigem controle do computador.

## Licença

Este repositório ainda não declara uma licença de código aberto. Até que uma licença seja adicionada, não presuma que o código pode ser redistribuído ou utilizado fora dos termos legais aplicáveis.
