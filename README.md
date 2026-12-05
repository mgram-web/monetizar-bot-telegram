<p align="center">
  <a href="https://mgram.biz/es?utm_source=github&utm_medium=monetizar-bot-telegram&utm_campaign=es&utm_content=banner"><img src="assets/banner.png" alt="Monetiza tu bot de Telegram" width="100%"></a>
</p>

<p align="center">
  <a href="https://github.com/mgram-web/monetizar-bot-telegram/actions/workflows/ci.yml"><img alt="tests" src="https://github.com/mgram-web/monetizar-bot-telegram/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Python 3.10+" src="https://img.shields.io/badge/python-3.10%2B-f2c94c?labelColor=111111">
  <img alt="aiogram 3" src="https://img.shields.io/badge/aiogram-3.x-f2c94c?labelColor=111111">
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-f2c94c?labelColor=111111"></a>
  <a href="https://t.me/mgram?start=gh_e_es_badge"><img alt="@mgram" src="https://img.shields.io/badge/Telegram-@mgram-f2c94c?labelColor=111111&logo=telegram&logoColor=white"></a>
</p>

# Monetiza tu bot de Telegram

**Una plantilla lista para que tu bot de Telegram genere ingresos, en un solo archivo de Python.**

Este repositorio conecta tu bot de Telegram a la red publicitaria [MGRAM](https://mgram.biz/es?utm_source=github&utm_medium=monetizar-bot-telegram&utm_campaign=es&utm_content=lead). Antes de responder, el bot muestra **tareas de patrocinadores** (unirse a un canal, iniciar un bot): es la suscripción obligatoria; después de una respuesta útil muestra un **Reply Ad** breve. Recibes el **70% de cada anuncio**, desde el primer usuario, con retiros en USDT. Si MGRAM no responde o no hay tareas, el usuario sigue sin más: tu bot nunca se rompe.

## Qué incluye

| | |
|---|---|
| [`mgram_gate.py`](mgram_gate.py) | Toda la integración: cliente de la API, puerta para aiogram 3, botón «Comprobar», Reply Ads |
| [`bot.py`](bot.py) | Un bot que funciona: puerta en una línea, anuncio tras la respuesta |
| [`tests/`](tests/) | Tests del cliente y de la puerta, en cada push |
| [`.env.example`](.env.example) | Las dos claves que necesitas |

## Cómo funciona

| Paso | Qué ve el usuario | Llamada a la API |
|:---:|---|---|
| 1 | Escribe a tu bot | — |
| 2 | Botones de patrocinadores y «✅ Comprobar» | `POST /tasks` |
| 3 | Pulsa «Comprobar» y obtiene acceso | `POST /tasks/check` |
| 4 | La respuesta de tu bot | — |
| 5 | Un anuncio breve de tu bot | `POST /reply-ads/show` |

## Inicio rápido

1. Conecta tu bot en [@mgram](https://t.me/mgram?start=add_token-gh_e_es): envía su token de @BotFather (el mensaje se borra al instante).
2. En @mgram: **estadísticas del bot → Settings → API access**; copia la clave.
3. Ejecútalo:

```bash
git clone https://github.com/mgram-web/monetizar-bot-telegram
cd monetizar-bot-telegram
pip install -r requirements.txt
BOT_TOKEN=123:ABC MGRAM_API_KEY=your_key python bot.py
```

```python
from mgram_gate import MgramClient, MgramGate

gate = MgramGate(MgramClient(MGRAM_API_KEY))
gate.setup(dp)               # tareas de patrocinadores antes de la respuesta
...
await gate.show_ad(message)  # un anuncio tras la respuesta útil
```

## Cuánto ganas

| Formato | Desde qué tamaño | Te pagan |
|---|---|---|
| Tareas de patrocinadores | el primer usuario | por cada suscripción o inicio que confirma Telegram |
| Reply Ads | 50 usuarios | por cada 1.000 impresiones entregadas |
| Mensajes masivos (se activan en @mgram) | 50 usuarios | por cada mensaje entregado |

Tarifas actuales: [mgram.biz/es/monetizar-bot-telegram](https://mgram.biz/es/monetizar-bot-telegram?utm_source=github&utm_medium=monetizar-bot-telegram&utm_campaign=es&utm_content=rates). Las granjas y las repeticiones nunca se pagan. Hoy la mayoría de las campañas son de anunciantes de habla rusa.

## Ajustes

| Parámetro | Por defecto | Qué hace |
|---|---|---|
| `skip_ttl` | 600 | segundos sin volver a comprobar a quien ya pasó |
| `skip_commands` | `("/help",)` | comandos que nunca pasan por la puerta |
| `texts` | `TEXTS` | los textos de la ventana en el idioma de tu bot |

## Preguntas frecuentes

<details><summary><b>¿Puede romper mi bot?</b></summary>

No. Cualquier error o demora de la API de MGRAM significa «dejar pasar al usuario».

</details>
<details><summary><b>¿Mi token está seguro?</b></summary>

El mensaje con el token se borra al instante y puedes regenerarlo en @BotFather cuando quieras. La clave de API queda solo en tu servidor.

</details>
<details><summary><b>¿Cómo cobro?</b></summary>

A CryptoBot o en USDT por la red TON, sin documentos.

</details>
<details><summary><b>¿Necesito un bot grande?</b></summary>

No: las tareas de patrocinadores funcionan desde el primer usuario.

</details>

## En otros idiomas

[English](https://github.com/mgram-web/telegram-bot-monetization) &nbsp;·&nbsp; [Русский](https://github.com/mgram-web/monetizaciya-telegram-bota) &nbsp;·&nbsp; [Português](https://github.com/mgram-web/ganhar-dinheiro-bot-telegram) &nbsp;·&nbsp; [Bahasa Indonesia](https://github.com/mgram-web/monetisasi-bot-telegram) &nbsp;·&nbsp; [Türkçe](https://github.com/mgram-web/telegram-bot-para-kazanma)

## Contacto

| | |
|---|---|
| Bot | [@mgram](https://t.me/mgram?start=gh_e_es_contacts) |
| Soporte | [support@mgram.biz](mailto:support@mgram.biz) |
| Sitio | [mgram.biz](https://mgram.biz/es?utm_source=github&utm_medium=monetizar-bot-telegram&utm_campaign=es&utm_content=contacts) |
| Referencia de la API | [api.mgram.biz](https://api.mgram.biz/?utm_source=github&utm_medium=monetizar-bot-telegram&utm_campaign=es&utm_content=contacts) · [OpenAPI](https://mgram.biz/openapi.json) |
| SDK de Python | [mgram-sdk](https://github.com/mgram-web/mgram-sdk) |
| Telegram | [@mgram_channel](https://t.me/mgram_channel) · [@mgram_chat](https://t.me/mgram_chat) |

<sub>MIT © MGRAM</sub>
