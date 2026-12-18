# ARA 1442 — Redshift Calculator

[English](README.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="logo">

> Deslize uma linha espectral para o vermelho e leia o universo em expansão.

## O que faz

Calcula o redshift z a partir dos comprimentos de onda observado e de repouso, a velocidade de recessão relativística, distância comóvel e tempo de retrospecto aproximados (cosmologia plana só com H0) e o fator de escala cósmico. Interface trilíngue EN/PT/ES com controle de deslocamento do espectro.

![print](assets/print.png)

Demo determinística (offline, dados fictícios fixos, data de referência 2026-12-18):

```text
redshift z: 0.5
recession velocity (km/s): 115304.8
distance (Mpc, approx.): 1736.51
lookback (Gyr, approx.): 4.656
{"redshift_z": 0.5, "velocity_km_s": 115304.8, "beta": 0.384615, "distance_mpc": 1736.51, "lookback_gyr": 4.656, "scale_factor": 0.666667}
```

Gráfico gerado pelo próprio agent (comando `grafico`):

![grafico](assets/grafico.svg)

## Como rodar

```sh
./bin/ara1442 demo
./bin/ara1442 calc exemplo/linha.json
./bin/ara1442 grafico assets/grafico.svg
./bin/ara1442 serve   # http://127.0.0.1:14420
```

Python 3.10+, só biblioteca padrão, zero dependências. `--lang en|pt|es` localiza os rótulos da CLI.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1442","porta":14420}`
- `GET /api/demo`
- `POST /api/calc` with JSON `{"observed_nm": 984.42, "rest_nm": 656.28, "h0": 70}`

## Testes

```sh
make check
```

Testes unitários cobrem a física, a página trilíngue (mesmas chaves i18n em EN/PT/ES, seletor, preferência salva) e os três READMEs linkados.

## Privacidade

Local e privado: escuta só em 127.0.0.1:14420, sem chamadas de rede, sem telemetria, nada armazenado.

## Limites honestos

Limites honestos: distância/retrospecto usam aproximação plana só com H0 (sem integral de energia escura); para distâncias de pesquisa use uma calculadora cosmológica completa. A velocidade usa a fórmula Doppler relativística como apoio intuitivo.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
