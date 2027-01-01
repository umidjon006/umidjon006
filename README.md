<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="I build AI customers that hang up on you. An animated practice call in which an AI customer loses patience and ends the call.">
</picture>

## 👋 Hi, I'm Umidjon

I'm a full-stack developer from Uzbekistan. I put AI inside products people use at work: sales training, shop management and online exams.

Open to full-stack and AI engineering roles, in Uzbekistan or remote.

### Three projects worth a look

**🎧 [Mijoz-AI](https://github.com/umidjon006/Mijoz-AI): an AI customer for sales training**<br>
Salespeople talk to it by text or voice in Uzbek. It has a mood, hides its real objection, and may end the call if it is treated badly. Afterwards it scores the conversation.<br>
`TypeScript` `React` `Fastify` `PostgreSQL` `Gemini`

**📱 [TelefonZona](https://github.com/umidjon006/TelefonZona): a shop you can run by talking to Claude**<br>
Sales, stock and debts for a phone accessories shop. It includes an MCP server, so the owner can ask Claude to record a delivery, check the preview and then confirm it.<br>
`Node.js` `SQLite` `PWA` `OAuth 2.1` `MCP` · **189 automated tests passing**

**📝 [TestAPI](https://github.com/umidjon006/TestAPI): online exams for learning centres**<br>
Teachers build a test and share one link. Students answer a random set of questions per section and see their score at once.<br>
`PHP` `Laravel 12` `Sanctum` `REST API`

### How I make AI safe to rely on

| The risk | What I did about it | Code |
| :-- | :-- | :-- |
| The model invents a quote to justify a score | Every quote is matched against the saved transcript. No match, no score. | [evidence.ts](https://github.com/umidjon006/Mijoz-AI/blob/HEAD/module/backend/src/training/scoring/evidence.ts) |
| The AI changes business data by mistake | It prepares a preview first, and saves only after a person agrees. | [mcp-write.js](https://github.com/umidjon006/TelefonZona/blob/HEAD/server/mcp-write.js) |
| The character behaves differently every time | Patience and mood limits are rules in code, not wishes in a prompt. | [content-rules.ts](https://github.com/umidjon006/Mijoz-AI/blob/HEAD/module/backend/src/training/scenario/content-rules.ts) |
| Tests are slow, paid and random | A fake model stands in, so the logic is checked without any API calls. | [fake-llm.ts](https://github.com/umidjon006/Mijoz-AI/blob/HEAD/module/backend/src/training/testing/fake-llm.ts) |

I also build with AI coding agents such as Claude Code.

### Tools I use

![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black) ![PHP](https://img.shields.io/badge/PHP-777BB4?logo=php&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)

![React](https://img.shields.io/badge/React-20232A?logo=react&logoColor=61DAFB) ![Node.js](https://img.shields.io/badge/Node.js-5FA04E?logo=nodedotjs&logoColor=white) ![Fastify](https://img.shields.io/badge/Fastify-000000?logo=fastify&logoColor=white) ![Laravel](https://img.shields.io/badge/Laravel-FF2D20?logo=laravel&logoColor=white) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)

![Claude](https://img.shields.io/badge/Claude-D97757?logo=claude&logoColor=white) ![Gemini](https://img.shields.io/badge/Gemini-8E75B2?logo=googlegemini&logoColor=white) ![MCP](https://img.shields.io/badge/MCP-000000?logo=modelcontextprotocol&logoColor=white) ![Telegram bots](https://img.shields.io/badge/Telegram_bots-26A5E4?logo=telegram&logoColor=white)

### My last 12 months on GitHub

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img src="assets/stats-light.svg" width="100%" alt="GitHub contributions, longest streak and active days over the last 12 months">
</picture>

<details>
<summary>🇺🇿 O'zbekcha</summary>

Assalomu alaykum! Men Umidjon, O'zbekistonlik full-stack dasturchiman. Sun'iy intellektni kundalik ishga yordam beradigan mahsulotlarga qo'shaman: sotuvchilar uchun AI mijoz trenajyori, Claude orqali boshqariladigan do'kon tizimi va o'quv markazlari uchun onlayn testlar.

</details>
