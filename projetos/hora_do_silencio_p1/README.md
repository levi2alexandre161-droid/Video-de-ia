# A Hora do Silêncio · Parte 1

O episódio de @seriesanimadas.br tem 85 segundos. As ilustrações são desenhadas em Cairo nos módulos de `cenas/`. O vídeo de referência não participa da montagem.

## Renderização local

Nesta pasta, use Python 3.12, FFmpeg com libx264, libcairo2 e DejaVu Sans Bold.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python video.py
python validar.py
```

O resultado fica em `saida/hora_do_silencio_p1.mp4`. A validação confere a resolução, o total de quadros, a duração, a presença de voz nos blocos, o corte para preto e branco e a decodificação.

## GitHub

Após o envio do projeto e do workflow à branch padrão, selecione **Actions → A Hora do Silêncio · Parte 1 → Run workflow**. O artefato **hora_do_silencio_p1** contém o MP4. O workflow usa por padrão a voz incluída no repositório. A caixa Edge solicita uma síntese nova e requer conexão com o serviço de voz.

## Narração e desenho

- `roteiro.json` guarda os cinco intervalos e as falas. `marcas.json` delimita cada bloco gravado. As legendas dividem o tempo do bloco em grupos de até três palavras, com tempos aproximados dentro da frase.
- `voz.flac` usa Faber, português brasileiro, com ritmo reduzido. O áudio é gerado a partir de [Faber medium](https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-pt_BR-faber-medium.tar.bz2), conjunto de treinamento CC0. Para refazer com o modelo extraído, instale piper-tts==1.9.2 e execute `python voz.py /caminho/pt_BR-faber-medium.onnx` com o JSON do modelo ao lado do ONNX.
- Para substituir a narração pelo Edge, instale edge-tts==7.4.2 e execute `python voz.py`. As duas opções de síntese recriam voz e marcas. Renderize novamente em seguida.
- `cenas/arte.py` define personagens e cenários. `cenas/planos.py` controla os cortes, movimentos, legendas e a mudança para tons de cinza. Ao alterar o roteiro, confira os tempos dos cortes e dos efeitos em `video.py`.

