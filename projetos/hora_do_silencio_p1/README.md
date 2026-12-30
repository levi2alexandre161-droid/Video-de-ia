# A Hora do Silêncio · Parte 1

O episódio de @seriesanimadas.br tem 54,22 segundos. As ilustrações são desenhadas em Cairo nos módulos de `cenas/`. O vídeo de referência não participa da montagem.

## Renderização local

Nesta pasta, use Python 3.12, FFmpeg com libx264, libcairo2 e DejaVu Sans Bold.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python video.py
python validar.py
```

O resultado fica em `saida/oficial/hora_do_silencio_p1.mp4`. O workflow manual **A Hora do Silêncio · Parte 1** empacota esse MP4 no artefato `hora_do_silencio_p1`.

## Montagem da voz oficial

Os cinco arquivos em `audio/` entram em ordem numérica. A montagem usa a velocidade original e as pausas já gravadas. O áudio é decodificado em 48 kHz e recebe somente o silêncio necessário para fechar o último quadro. A mixagem reduz os efeitos em até 3 dB durante a narração.

`roteiro.json` conserva a escala de tempo da animação original. Cada linha de `tempos.json` contém o instante da animação, o início e o fim da fala no respectivo MP3, em segundos. A montagem interpola os movimentos e os efeitos entre essas referências. As legendas centrais dividem cada frase em grupos de até três palavras com duração estimada. O corte para preto e branco ocorre na entrada do quinto arquivo.

A renderização oficial usa apenas os MP3 locais. Os arquivos históricos voz.flac, marcas.json e voz.py não participam desta versão.

## Versão polida

Use `python video.py --polido` e `python validar.py --polido`. O MP4 e a mixagem ficam em `saida/polido/`.

O modo polido encurta as pausas registradas em `montagem.py` e recalcula os tempos com os mesmos cinco MP3. Mantém a velocidade original da voz. A ambiência grave, a chuva, o som da aproximação do carro e o impacto curto do corte são gerados na mixagem. O volume dos efeitos baixa automaticamente durante a fala.

