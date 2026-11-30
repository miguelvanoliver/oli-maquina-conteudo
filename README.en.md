<p align="center">
  <img src="docs/banner-en.png" alt="Content skills for your AI agent: video, motion, design, Instagram and decks. By OLI Growth." width="100%">
</p>

<p align="center"><a href="README.md">Português</a> · <b>English</b></p>

# Content Machine · OLI Growth

An open kit for making content with AI without everything coming out looking the same. Two things live here:

1. **Content skills** (`skills/`): ready-made instructions that teach your AI agent to do video, motion, web design,
   Instagram, decks and copy the right way. Free, MIT licensed. The skills are written in Brazilian Portuguese; modern
   models follow them fine in any language, and you can ask your agent to answer in English.
2. **The Content Machine app** (repository root): a post generator that runs on your own account, with your own AI key.

---

## Skills: what's inside

| Area | What your agent learns to do |
|---|---|
| **Video** | edit reels with ffmpeg and Remotion, script and prompt AI-generated video, transcribe and download references to study |
| **Motion** | animate websites with GSAP, decide when an interface should move, review animation that overdoes it |
| **Design** | art direction for websites, scroll-driven storytelling pages, key visual, carousels, image to code, and a pass that removes the "made by AI" look |
| **Instagram** | reel scripts, captions, stories, weekly plan, profile audit, replies to comments and DMs |
| **Decks** | single-file HTML decks for the stage, PowerPoint built from code, isometric technical diagrams |
| **Copy** | brand voice, writing that sounds human, and the content pipeline from brief to analytics |

Full list with what each skill does: [`skills/README.md`](skills/README.md).

## How to use the skills

A skill is a folder with a `SKILL.md` file. Your agent reads its description and kicks in on its own when your request
matches. You don't need to call it by name.

**1. Get the repository**

```bash
git clone https://github.com/miguelvanoliver/oli-maquina-conteudo.git
```

No git? Use **Code → Download ZIP** at the top of this page.

**2. Copy the skills you want into Claude Code's skills folder**

| Where | Applies to |
|---|---|
| `~/.claude/skills/` | all your projects |
| `.claude/skills/` inside a project | that project only |

macOS / Linux, all at once:

```bash
mkdir -p ~/.claude/skills && cp -r oli-maquina-conteudo/skills/*/ ~/.claude/skills/
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Get-ChildItem oli-maquina-conteudo\skills -Directory | Copy-Item -Destination "$HOME\.claude\skills" -Recurse
```

**3. Fill in your brand**

The skills ship with bracketed fields such as `[SUA MARCA]` (your brand), `[SEU PÚBLICO]` (your audience) and
`[PALETA DA MARCA]` (brand palette). Start with `voz-da-marca` (brand voice) and `key-visual`: the other skills read what
you define there.

**4. Ask the way you normally would**

> "Write a 30-second reel script about my client's most common mistake."
> "Build the landing page for this product with one scroll moment."
> "Review the animations on this page and cut the excess."

Works in Claude Code. Other agents that read `SKILL.md` can use them too; in a regular chat (ChatGPT, Gemini), paste
the contents of `SKILL.md` into the project instructions.

**Costs:** no skill here calls a paid service on its own. When a step uses a paid image, video or voice generator,
the skill tells the agent to estimate the cost and ask for your approval first.

---

## Want the whole system set up?

The skills teach your agent how to **make** each piece. What's missing is someone who knows **which** piece to make,
for whom, and in what order.

**[Protocolo OLI](https://oligrowth.com/protocolo/?utm_source=github&utm_medium=readme-en&utm_campaign=maquina-conteudo)**
sets up one agent per area of your business (Marketing, Sales and Operations), all reading the same memory of your
company, on the AI account you already have. The foundation, the **Agentic Brain**, is free. The product is in
Portuguese.

**→ [Start for free](https://oligrowth.com/protocolo/?utm_source=github&utm_medium=readme-en&utm_campaign=maquina-conteudo)**

---

## The Content Machine app

A post generator in your brand's tone. It runs on **your** account with **your** AI key; nobody else sees what you generate.

### Install (once, about 3 minutes)

1. Click the deploy button you received. It creates a copy of this project on **your** account.
2. When asked for an environment variable, paste your AI key.

   **Free option to start, Google Gemini:** at `aistudio.google.com/apikey`, sign in and click *Create API key*.
   No card needed. Paste it into `GEMINI_API_KEY`.

   **Paid option with higher quality, Anthropic:** `console.anthropic.com` → API Keys → Create Key (requires prepaid
   credit). Paste it into `ANTHROPIC_API_KEY`.

   If you fill in both, the app uses Gemini.
3. Wait for it to finish and open the address it shows.

### Use

- **Generate:** write the brief as you would to a colleague, pick a format, click generate. Edit on screen, copy, publish.
- **Brand:** the identity applied to every generation (voice, audience, topics, what to avoid). Paste 1 to 3 of your own
  texts as "examples": it's what improves results the most.
- **Skill kit:** the rules the app applies. They're yours: read, copy, adapt.

### Cost

On Gemini, the free tier usually covers a small business. On Anthropic, the cost goes straight to your account there,
cents per generation. Either way it's **your** account: no subscription, no middleman.

### Adjust

- Brand identity: **Brand** tab (saved in your browser).
- Project defaults: `oli.config.json`.
- Rules per format: `api/generate.js`, in the `FORMATOS` object.
- Switch the model: `OLI_MODELO` variable in the project settings.
- Test without spending: `OLI_MOCK=1` makes the app answer without calling the AI.

> The app's interface is in Portuguese.

---

## License

Code and skills under the MIT license. Use, adapt and share; keep the license notice.
Third-party skills that pair well with this kit are listed in [`skills/TERCEIROS.md`](skills/TERCEIROS.md), each with its
author's license.

Made by **[OLI Growth](https://oligrowth.com/?utm_source=github&utm_medium=readme-en&utm_campaign=maquina-conteudo)**.
