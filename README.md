<p align="center">
  <img src="docs/banner.png" alt="Skills de conteúdo para o seu agente de IA: vídeo, motion, design, Instagram e apresentação. Por OLI Growth." width="100%">
</p>

<p align="center"><b>Português</b> · <a href="README.en.md">English</a></p>

# Máquina de Conteúdo · OLI Growth

Um kit aberto para produzir conteúdo com IA sem que tudo saia com a mesma cara. São duas coisas no mesmo lugar:

1. **Skills de conteúdo** (`skills/`): instruções prontas para o seu agente de IA fazer vídeo, motion, design de site,
   Instagram, apresentação e texto do jeito certo. Grátis, em português, licença MIT.
2. **O app Máquina de Conteúdo** (raiz do repositório): um gerador de posts que roda na sua conta, com a sua chave de IA.

---

## Skills: o que tem aqui

| Área | O que o agente passa a saber fazer |
|---|---|
| **Vídeo** | editar reel com ffmpeg e Remotion, roteiro e prompt para vídeo com IA, transcrever e baixar referência para estudo |
| **Motion** | animar site com GSAP, decidir quando uma interface deve se mexer e revisar animação que exagera |
| **Design** | direção de arte de site, site em que a rolagem conta uma história, key visual, carrossel, imagem para código, e a passagem que tira a "cara de IA" de uma peça |
| **Instagram** | roteiro de reel, legenda, stories, plano semanal, auditoria de perfil e resposta a comentário e DM |
| **Apresentação** | deck em HTML para palco, deck em PowerPoint gerado por código e figura técnica isométrica |
| **Texto** | voz da marca, texto que soa humano e a esteira de produção de conteúdo do briefing à análise |

Lista completa, com o que cada skill faz: [`skills/README.md`](skills/README.md).

## Como usar as skills

Uma skill é uma pasta com um arquivo `SKILL.md`. O agente lê a descrição e entra em ação sozinho quando o seu pedido
combina com ela. Você não precisa chamar pelo nome.

**1. Baixe o repositório**

```bash
git clone https://github.com/miguelvanoliver/oli-maquina-conteudo.git
```

Sem git: botão **Code → Download ZIP** aqui em cima.

**2. Copie as skills que quiser para a pasta de skills do Claude Code**

| Onde copiar | Vale para |
|---|---|
| `~/.claude/skills/` | todos os seus projetos |
| `.claude/skills/` dentro do projeto | só aquele projeto |

macOS / Linux, todas de uma vez:

```bash
mkdir -p ~/.claude/skills && cp -r oli-maquina-conteudo/skills/*/ ~/.claude/skills/
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Get-ChildItem oli-maquina-conteudo\skills -Directory | Copy-Item -Destination "$HOME\.claude\skills" -Recurse
```

**3. Preencha com a sua marca**

As skills vêm com campos entre colchetes: `[SUA MARCA]`, `[SEU PÚBLICO]`, `[PALETA DA MARCA]`. Comece pela
`voz-da-marca` e pela `key-visual`: as outras leem o que você definir ali.

**4. Peça normalmente**

> "Roteiro de reel de 30 segundos sobre o erro mais comum do meu cliente."
> "Monta a landing desse produto com um momento de rolagem."
> "Revisa as animações dessa página e corta o excesso."

Funciona no Claude Code. Outros agentes que leem `SKILL.md` também usam; em chat comum (ChatGPT, Gemini), cole o
conteúdo do `SKILL.md` nas instruções do projeto.

**Custos:** nenhuma skill daqui chama serviço pago sozinha. Quando um passo usa um gerador pago de imagem, vídeo ou
voz, a skill manda estimar o custo e pedir a sua aprovação antes.

---

## Quer o sistema inteiro montado?

As skills ensinam o agente a **fazer** cada peça. Falta quem saiba **qual** peça fazer, para quem e em que ordem.

O **[Protocolo OLI](https://oligrowth.com/protocolo/?utm_source=github&utm_medium=readme&utm_campaign=maquina-conteudo)**
monta um agente por setor da sua empresa (Marketing, Vendas e Operações), todos lendo a mesma memória do seu negócio, na
conta de IA que você já tem. A base, o **Cérebro Agêntico**, abre de graça.

**→ [Começar de graça](https://oligrowth.com/protocolo/?utm_source=github&utm_medium=readme&utm_campaign=maquina-conteudo)**

---

## O app Máquina de Conteúdo

Um gerador de posts no tom da sua marca. Roda na **sua** conta, com a **sua** chave de IA; ninguém mais vê o que você gera.

### Instalar (uma vez, uns 3 minutos)

1. Clique no botão de publicar que você recebeu. Ele cria uma cópia deste projeto na **sua** conta.
2. Quando pedir a variável de ambiente, cole a sua chave de IA.

   **Opção grátis para começar, Google Gemini:** em `aistudio.google.com/apikey`, entre com a conta Google e clique em
   *Create API key*. Não pede cartão. Cole em `GEMINI_API_KEY`.

   **Opção paga, com mais qualidade, Anthropic:** `console.anthropic.com` → API Keys → Create Key (exige crédito
   pré-pago). Cole em `ANTHROPIC_API_KEY`.

   Se você preencher as duas, o sistema usa a do Gemini.
3. Espere terminar e abra o endereço que aparecer.

### Usar

- **Gerar:** escreva o briefing como falaria com um colega, escolha o formato e clique em gerar. Edite na tela, copie e publique.
- **Marca:** a identidade que entra em toda geração (voz, público, temas, o que evitar). Cole 1 a 3 textos seus em
  "exemplos": é o que mais melhora o resultado.
- **Kit de skills:** as regras que o app aplica. São suas: leia, copie, adapte.

### Custo

No Gemini, o nível gratuito costuma cobrir o uso de um negócio pequeno. Na Anthropic, o custo vai direto para a sua
conta lá, em centavos por geração. Em qualquer caso é a **sua** conta: sem mensalidade e sem intermediário.

### Ajustar

- Identidade da marca: aba **Marca** (fica salva no seu navegador).
- Padrão do projeto: `oli.config.json`.
- Regras de cada formato: `api/generate.js`, no objeto `FORMATOS`.
- Trocar o modelo: variável `OLI_MODELO` nas configurações do projeto.
- Testar sem gastar: `OLI_MOCK=1` nas variáveis de ambiente faz o app responder sem chamar a IA.

---

## Licença

Código e skills sob licença MIT. Use, adapte e distribua; mantenha o aviso de licença.
Skills de terceiros que combinam com o kit estão em [`skills/TERCEIROS.md`](skills/TERCEIROS.md), cada uma com a licença do autor.

Feito por **[OLI Growth](https://oligrowth.com/?utm_source=github&utm_medium=readme&utm_campaign=maquina-conteudo)**.
