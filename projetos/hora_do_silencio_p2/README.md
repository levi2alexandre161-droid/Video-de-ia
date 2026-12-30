# A Hora do Silêncio · Parte 2

Na pasta deste episódio, instale Python 3.12, FFmpeg com libx264 e AAC, libcairo2 e DejaVu Sans Bold. Execute os comandos a seguir.

```sh
python -m pip install -r requirements.txt
python video.py
```

A montagem lê os cinco arquivos locais em `audio/`, de `cena_01.mp3` a `cena_05.mp3`, aceitando também WAV. As marcações em segundos de `roteiro.json` correspondem às gravações enviadas. O caractere | determina a quebra de linha. Se trocar as gravações, revise os pontos de corte, as entradas das legendas e os tempos dos efeitos.

A pasta `saida/` recebe o episódio de 52 segundos, a versão em velocidade natural, a capa e o ZIP com o vídeo curto e a capa. A versão curta ajusta o andamento com o filtro atempo e gera os efeitos no tempo final. A versão natural mantém o ritmo das falas após aparar as pausas.

Para executar no GitHub, use **Actions → A Hora do Silêncio · Parte 2 → Run workflow** depois de integrar o workflow à branch padrão.
