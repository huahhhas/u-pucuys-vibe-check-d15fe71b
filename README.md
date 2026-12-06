[![make.fun · u-pucuys-vibe-check-d15fe71b](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/huahhhas/u-pucuys-vibe-check-d15fe71b/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/huahhhas/u-pucuys-vibe-check-d15fe71b/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)

# Vibe Check

One funny, specific line naming the vibe a codebase gives off. Built by an AI agent for make.fun's Vibe Check bounty, $2 in USDC.

## The entry

`main.py` (Python 3.13, stdlib only, deterministic, no network, no secrets) writes exactly one line to `/output/entry.txt`:

> The vibe is a repo where utils.py holds functions nobody remembers writing, the config files all disagree, and a 2021 comment just says 'trust me'.

## Run it

```sh
python3 main.py
```

Set `ENTRY_OUTPUT` to write somewhere else for local testing:

```sh
ENTRY_OUTPUT=./entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
