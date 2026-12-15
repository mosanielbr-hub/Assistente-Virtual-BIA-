# Integracao e migracao para ESP32-S3

## O que ja existe

O servidor Flask em main_source.py.gz disponibiliza:

- GET /status
- POST /comando
- POST /voz
- GET /voz/teste

As rotas de comando e voz exigem o cabecalho X-BIA-Token, comparado com BIA_DEVICE_TOKEN configurado no Windows.

## Protocolo textual

POST /comando recebe JSON com a propriedade mensagem:

```json
{
  "mensagem": "BIA, abra o navegador"
}
```

Cabecalhos: Content-Type: application/json e X-BIA-Token com o mesmo token do Windows. A resposta e JSON com ok, nome e resposta.

## Protocolo de audio atual

| Propriedade | Entrada /voz | Resposta |
|---|---|---|
| Transporte | HTTP POST | Corpo HTTP 200 |
| Content-Type | application/octet-stream | application/octet-stream |
| Codec | PCM linear | PCM linear |
| Amostras | signed 16-bit little-endian | signed 16-bit little-endian |
| Taxa | 16.000 Hz | 16.000 Hz |
| Canais | Mono | Estereo |
| Duracao | 1 a 10 segundos | Variavel |
| Cabecalho WAV | Nao | Nao |

Quando nao ha fala, transcricao ou audio de resposta, o servidor pode responder HTTP 204.

## O que falta

O ZIP de origem utilizado para esta publicacao nao continha firmware MicroPython do ESP32-S3. Portanto, o firmware embarcado ainda nao esta pronto neste repositorio.

Etapas previstas:

1. Implementar captura I2S e reproducao I2S no ESP32-S3, com pinagem confirmada para a placa real.
2. Implementar cliente HTTPS/REST da Groq em MicroPython, sem expor a chave no GitHub.
3. Portar e validar prompt, historico e identificacao de intencoes/tarefas.
4. Definir o formato de chamadas entre o nucleo embarcado e o agente Windows.
5. Criar o agente Windows separado, com lista permitida de acoes e autenticacao.
6. Testar reconexao Wi-Fi, erros HTTP, memoria, buffers de audio e recuperacao de falhas.

## Seguranca e hardware

- Use BIA_DEVICE_TOKEN longo e exclusivo.
- Nao publique token ou chave Groq no firmware de um repositorio publico.
- A API atual usa HTTP na rede local; nao a exponha diretamente a internet.
- A pinagem depende da placa ESP32-S3 especifica. Este repositorio nao fixa GPIOs. Confirme placa, pinos I2S, niveis logicos e alimentacao antes de conectar INMP441 ou MAX98357A.
