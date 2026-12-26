# GeoChronos | 时空溯源

**One photo. Where and when?**

[简体中文](README.zh-CN.md) · [Latest V5.2 prompt (Chinese)](PROMPT-V5.2.zh-CN.txt) · [V5.1 archive](PROMPT-V5.1.zh-CN.txt) · [Benchmark protocol](BENCHMARK.md)

GeoChronos is an experimental prompt and evaluation framework for multimodal AI: infer where and when a photograph was taken from its visible pixels, assisted by independently obtained public geographical, historical, meteorological and astronomical evidence.

It is **not** a trained model or an automated global geolocation engine. Metre-level location and second-level timing are research goals, not established performance.

## What is new in V5.2?

V5.2 is the current prompt. It prioritizes identifying the exact camera position, then the date, then the time; investigators choose the most effective methods rather than follow mandatory steps. It retains fair-testing and evidence-integrity rules, and permits unknown auxiliary parameters. V5.1 remains available for comparison. V5.2 has not yet been independently benchmarked.

## First experiment: Takaoka, Japan (V5.1)

![Sanitized photograph of Otogi-no-Mori Park](cases/takaoka-001/photo.jpg)

| Metric | Locked prediction | Reported reference | Error |
|---|---|---|---|
| Country, prefecture, city | Japan, Toyama, Takaoka | Japan, Toyama, Takaoka | Match |
| Building | Takaoka Otogi-no-Mori Park, Mori Hall | Same building | Match |
| Coordinates | 36.725594, 136.999750 | approx. 36.726330, 137.005520 | approx. 521 m (previously reported as ~522 m) |
| Date | 2025-08-08 (guess) | 2025-08-08 | 0 days |
| Local time (JST) | 11:40:29 (guess) | 11:44:15 | 226 s early |
| 35 mm equivalent focal length | 26.5 mm | 26 mm | 0.5 mm |

Single retrospective report, **n=1**; the coordinate reference was estimated from a map screenshot, not surveyed GPS. The prediction's ±8 m location interval was not met. No population accuracy or independently audited anti-leakage claim is made. See the [full case](cases/takaoka-001/CASE.md).

## Try it

1. Choose a photograph of a public place that you have permission to use. Remove metadata and identifying details before sharing.
2. Start an isolated session with history and memory disabled. Supply only the sanitized image and the latest V5.2 prompt (or V5.1 for a comparison run).
3. Save the single predictive answer before revealing any ground truth. Record model/version, available tools, run conditions and uncertainties.
4. Reveal the reference to a separate evaluator and score the locked answer:

```sh
python3 score.py cases/takaoka-001/case.json
python3 -m unittest discover -s tests
```

The included Python scorer requires only the standard library. The example is already revealed and is **not** a blind test for future runs.

## Ethical use

Only use consented or appropriately licensed photographs of public scenes. Do not use this project to locate private individuals, homes, stalking targets, or sensitive facilities. The predictor must not receive EXIF, filenames with clues, chat history, user information or reverse-image-search matches of the target photo. Public independent reference material is permitted. Report missing evidence honestly.

## License

MIT for the project's text and code. The example photograph is supplied by the contributor for documentation and is not automatically relicensed under MIT; confirm separate permission before redistribution. See [LICENSE](LICENSE).


支持 Evander Labs 的原创项目：https://afdian.com/a/evanderlabs
