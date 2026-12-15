# Seguranca e privacidade

## Arquivos que nunca devem entrar no Git

- GROQ_API_KEY e BIA_DEVICE_TOKEN.
- config_usuario.json (contatos, atalhos e projetos privados).
- memoria.json e lembretes_temporizadores.json.
- Audios de diagnostico e logs que possam conter transcricoes.

O .gitignore exclui esses arquivos. .env.example e config_usuario.example.json contem apenas campos vazios.

## API local

O servidor Flask escuta em 0.0.0.0:5000 para aceitar conexoes do ESP32. As rotas /comando, /voz e /voz/teste validam X-BIA-Token.

Boas praticas:

- Gere um token aleatorio de pelo menos 32 bytes.
- Configure o mesmo token no Windows e no ESP32.
- Nao compartilhe o token por mensagens ou commits.
- Nao crie encaminhamento de porta no roteador.
- Permita acesso a porta 5000 somente na rede privada e, se possivel, somente para o IP do dispositivo.
- HTTP nao criptografa o trafego; use somente uma rede confiavel.

## Acoes do computador

A BIA interage com janelas, mouse, teclado, navegador e WhatsApp na sessao ativa. Execute o programa somente em uma conta Windows sob seu controle. O envio de mensagens pelo WhatsApp deve continuar exigindo confirmacao explicita.

## Publicacao

Antes de cada commit, confira git status --short. Nao adicione .env, config_usuario.json, arquivos de memoria/agenda ou gravacoes WAV. Se um segredo for publicado acidentalmente, revogue ou rotacione a credencial; apagar o arquivo em outro commit nao invalida o segredo ja exposto no historico.
