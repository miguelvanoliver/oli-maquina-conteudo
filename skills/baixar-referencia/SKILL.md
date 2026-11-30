---
name: baixar-referencia
description: "Baixa vídeos PÚBLICOS de referência (YouTube, TikTok, Instagram, Pinterest, X/Twitter, Facebook, LinkedIn, Vimeo) direto na sua máquina, sem site de download, com ficha de crédito; e gera um kit de estudo quadro a quadro (folhas de contato, cortes detectados, quadros-chave, tiras de movimento e um ESTUDO.md). Local e grátis, via yt-dlp + ffmpeg. Use quando pedirem para baixar ou salvar um vídeo de referência a partir do link, estudar um vídeo quadro a quadro, montar storyboard de referência ou analisar o motion/design de um vídeo."
license: MIT
---

# Baixar referência de vídeo (e estudar quadro a quadro)

Responda no idioma em que o pedido foi feito; estas instruções estão em português, mas a entrega segue a língua do usuário.

## Como os apps de download funcionam (e por que não precisamos deles)
Sites e apps do tipo "baixar vídeo do TikTok/Instagram" fazem três coisas:
1. leem os **dados públicos da página** do post, o mesmo JSON que o navegador recebe para tocar o vídeo;
2. acham ali o **endereço do arquivo no CDN** da rede;
3. **repassam** o arquivo pelo servidor deles, com anúncio no meio.

O motor aberto que faz os passos 1 e 2 para centenas de sites é o **yt-dlp**, e é ele que esta skill usa, local.
Vantagens: sem site de terceiro (sem anúncio, sem malware, sem o link passar por servidor alheio), qualidade máxima e
metadados para a ficha de crédito. Não chamamos a API desses apps: observar a página pública é uma coisa; usar o
endpoint de outro serviço é outra.

## Ferramentas
- `yt-dlp` (`python -m pip install -U yt-dlp`). O TikTok costuma exigir `curl_cffi` no mesmo Python
  (`pip install curl_cffi`). O script acha o yt-dlp no PATH ou usa `python -m yt_dlp`.
- `ffmpeg` / `ffprobe` para o kit de estudo.
- Quando uma rede quebrar (elas mudam a página com frequência), atualize o yt-dlp. É pacote aberto e conhecido, mas
  é download: decida conscientemente antes de atualizar numa máquina de trabalho.

## Uso
Comandos em **bash** (macOS, Linux ou Git Bash no Windows). `$S` vai sempre entre aspas: a pasta pode ter espaço.
```bash
S="<PASTA DA SKILL>/scripts"
python "$S/baixar.py" "<url>" ["<url2>" ...]       # baixa em <REFERENCIAS_DIR ou ~/Videos/Referencias>/<data>_<rede>_<id>/
python "$S/baixar.py" "<url>" --so-info            # só a ficha, sem baixar o vídeo (ainda consulta a página e cria a pasta)
python "$S/baixar.py" "<url>" --trecho 0-15        # só um pedaço
python "$S/baixar.py" "<url>" --saida "<PASTA>"    # outra pasta de destino
python "$S/estudar.py" "<pasta da referência>"     # kit de estudo em <pasta>/estudo/
```
No PowerShell: `$S = "<PASTA DA SKILL>\scripts"` e `python "$S/baixar.py" "<url>"` (o resto igual).
O `baixar.py` termina com `N/M ok` (count-check) e sai com código 1 se algum link falhou, para um script que o chame
perceber a falha. O `estudar.py` sai com código 2 e uma mensagem se a pasta não tiver vídeo.

Cada pasta baixada tem `video.mp4` + `ficha.json` (autor, perfil, link canônico, data de publicação, duração,
resolução, licença quando houver, data do download e a regra de uso).

## Kit de estudo
`estudar.py` gera, em `<pasta>/estudo/`:
- **folhas de contato** a 4 quadros/s (cada folha = 7,5 s; cada linha = 2,5 s);
- **cortes detectados** pelo ffmpeg (`--limiar 0.2` por padrão; suba para detectar menos);
- **um quadro-chave** no meio de cada plano, em resolução alta, com o número do plano no nome (`chave_p04.png` é o
  plano 04 da tabela; plano de até 0,3 s fica sem quadro e a tabela diz isso);
- **tiras de 0,6 s** em volta de cada corte (é onde se lê o movimento de câmera e a transição);
- **`ESTUDO.md`** com a tabela de planos pronta.

Depois disso o trabalho é **olhar**: abrir as folhas (um modelo com visão lê as imagens; não confie só na
descrição), preencher câmera, diagramação, tipografia e transição de cada plano, e fechar com a tabela
"atributo → versão da sua marca".

Para guardar o estudo na sua base de notas: copie `ESTUDO.md` + imagens para a pasta de referências do projeto.
O vídeo fica fora da base de notas (vídeo pesa e pasta sincronizada sofre com arquivo grande).

## Regras (não negociáveis)
- **Só conteúdo público.** Post privado, de conta fechada ou que pede login: use o link público.
  `--cookies-chrome` (usa a sessão do seu Chrome) só quando você decidir, para um post que você já pode ver, e nunca
  para furar bloqueio.
- **Nada de contornar DRM, paywall ou anti-bot.** Se a rede bloqueia, pare e avise.
- **Referência, não matéria-prima.** Não repostar nem usar trecho em entrega sem licença. Copie **atributos** (ritmo,
  câmera, diagramação, tipografia), nunca marca, telas, personagem ou texto. A `ficha.json` guarda autor, link e data
  para dar crédito.
- **Disco:** referência estudada e não usada sai depois. Vídeo acumula rápido.

## Problemas comuns
| Mensagem | O que fazer |
|---|---|
| `login required` / `private` / `cookies` | link público, ou você decide usar `--cookies-chrome` |
| aviso de impersonation (TikTok) | instalar `curl_cffi` no mesmo Python do yt-dlp |
| `Unsupported URL` ou extrator `CURRENTLY BROKEN` | atualizar o yt-dlp |
| Pinterest de imagem (sem vídeo) | o yt-dlp só pega vídeo; imagem, salve pelo navegador |
| carrossel do Instagram | o script pega o 1º vídeo; para os outros, rode com o link de cada item |
| `UnicodeEncodeError` no console | `PYTHONIOENCODING=utf-8` |

## Combina com
- `transcrever-video`: a fala do mesmo vídeo, para estudar roteiro e gancho junto com a imagem.
- `producao-de-video`: o estudo vira atributo aplicado no seu próprio reel.
