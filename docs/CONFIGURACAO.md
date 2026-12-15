# Configuracao da BIA

A configuracao e dividida em dois arquivos locais. Os modelos ficam no repositorio; os arquivos preenchidos sao ignorados pelo Git.

## 1. Credenciais: .env

Copie .env.example para .env. Preencha GROQ_API_KEY com a chave da sua propria conta Groq. Gere um token novo para BIA_DEVICE_TOKEN:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Configure o mesmo token no Windows e no ESP32. Nao reutilize credenciais de outra pessoa.

Variaveis opcionais:

- BIA_STT_MODEL: modelo Faster-Whisper; padrao base.
- BIA_REQUIRE_WAKE_WORD: 1 exige a palavra BIA no inicio da fala; 0 desativa.
- BIA_TTS_GAIN: ganho do audio sintetizado; padrao 1.25.
- BIA_VOZ_DEBUG_WAV: 1 salva o ultimo audio recebido para diagnostico; 0 desativa.
- BIA_VOZ_RMS_MIN: limiar RMS para descartar silencio; padrao 0.002.

## 2. Dados pessoais: config_usuario.json

Copie config_usuario.example.json para config_usuario.json. Esse arquivo nao e enviado ao Git.

### Projetos GitHub

Cada chave e um apelido; o valor e o caminho proprietario/repositorio:

```json
"github_projects": {
  "meu projeto": "seu-usuario/nome-do-repositorio"
}
```

### Contatos WhatsApp

A chave e o apelido falado; o valor e o nome exato do contato no WhatsApp Web:

```json
"whatsapp_contacts": {
  "apelido": "Nome exato do contato"
}
```

Se nao houver apelido correspondente, a BIA usa o nome falado. O envio continua exigindo confirmacao explicita.

### Atalhos de sites

Cada chave e o apelido do site. A URL deve usar HTTP ou HTTPS. O titulo e usado para localizar uma aba existente:

```json
"web_shortcuts": {
  "portal": {
    "url": "https://exemplo.com/",
    "title": "Portal"
  }
}
```

Depois, use um comando como "abre portal". A configuracao e carregada ao iniciar a BIA; reinicie o programa depois de altera-la.

## 3. Memoria e agenda

memoria.json e lembretes_temporizadores.json sao criados automaticamente. Eles contem dados da instalacao e nao devem ser publicados.
