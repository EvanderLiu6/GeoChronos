# Case 001 — Takaoka Otogi-no-Mori Park / 高冈御伽之森公园

## Summary / 概况

This documents a single real V5.1 conversation. The final prediction was returned before the user revealed three reference screenshots. The source image is re-encoded without hidden metadata. No original photo filename, device name, screenshot status bar, account details, or unredacted reference screenshots are included in the repository. The image depicts a public building; no clearly identifiable people or vehicle plates were found on visual review.

本案例是一次实际 V5.1 测试的事后记录，先锁定预测，后揭晓三张参考截图。案例图重新编码，清除 EXIF、GPS 等隐藏元数据。原文件名、设备信息、截图状态栏及原始揭晓截图均不上传。未发现清晰可识别的人脸或车牌。原实验的完整工具日志和模型具体版本未独立取得，因此不宣称已审计盲测合规性。

![Sanitized case photograph](photo.jpg)

## Locked prediction / 揭晓前锁定的答案

| Field | Original prediction |
|---|---|
| Place | 日本富山县高冈市佐野1342，高冈御伽之森公园（高岡おとぎの森公園），森馆正门前停车场 |
| Coordinates | 36.725594°N, 136.999750°E |
| Position | 塔楼中心西北约65米 / ~65 m northwest of tower centre |
| Elevation / camera height | 11.4 m / 1.63 m |
| Bearing / pitch | 150° southeast / +12.8° |
| Equivalent focal length | approx. 26.5 mm |
| Solar elevation / azimuth | 69.0° / 168.4° |
| Date | 2025-08-08 (**guess / 竞猜**) |
| Time | 11:40:29 (**guess / 竞猜**) |
| Time zone | JST, UTC+09:00 |
| Declared uncertainty | location ±8 m; focal length ±3 mm; bearing ±5°; pitch ±2°; clock time approx. ±20 minutes; candidate dates could span seasons and years |

Original qualitative confidence: building extremely high; location and elevation high; camera height, focal length, bearing, pitch medium-high; solar position and clock hour/minute medium; year low; specific date very low; seconds extremely low. These are subjective levels, not calibrated probabilities.

[Predicted map point](https://maps.google.com/?q=36.725594,136.999750)

## Revealed reference and errors / 揭晓真值与误差

| Field | Prediction | Reference | Error |
|---|---|---|---|
| Country / region / city | Japan / Toyama / Takaoka | Same | Match |
| Building | Mori Hall | Mori Hall | Match |
| Coordinates | 36.725594, 136.999750 | approx. 36.726330, 137.005520 | ~521 m |
| Date | 2025-08-08 | 2025-08-08 | 0 days |
| Local time | 11:40:29 | 11:44:15 | 3 min 46 s early |
| Time zone | UTC+09:00 | UTC+09:00 | Match |
| Full timestamp | 2025-08-08 11:40:29 JST | 2025-08-08 11:44:15 JST | 226 s |
| Focal length | 26.5 mm | 26 mm | 0.5 mm |
| Camera position relative to tower, elevation, camera height, orientation, solar angles | As above | Not verified | Not scored |

### Evidence provenance

- Reference A: the post-reveal photo information screenshot shows 2025-08-08 at 11:44 and 26 mm equivalent focal length. Only necessary fields are transcribed.
- Reference B: date/time adjustment screen shows original photo timestamp **2025-08-08 11:44:15**, GMT+09:00.
- Reference C: a map screenshot places the photo near the public building. The earlier scorecard estimated 36.726330, 137.005520; the screenshot does **not** expose exact decimal GPS coordinates. The error was previously reported as about 522 m. Applying the standard Haversine formula to those approximate coordinates gives 520.7 m. The discrepancy is rounding / method, not evidence of higher spatial precision. [Approximate reference map point](https://maps.google.com/?q=36.726330,137.005520).
- The original locked answer is transcribed here, with user-visible output formatting normalized; there has been no post-reveal selection of a closer prediction. Raw screenshots are held privately rather than distributed.
- Prediction and reference are in [case.json](case.json); reproducible results in [score.json](score.json).

### Interpretation / 结论

The exact calendar date and the building matched the reported reference, but the approximate 521 m spatial error falls well outside the original ±8 m claim. The time estimate was 226 seconds early, not second-level accuracy. All unknown reference parameters remain unscored. This is one case, not an estimate of general success rate. The input for future independent blind tests must exclude this already revealed answer.

日期与建筑命中；定位误差约521米，未落在预测的±8米内。拍摄时刻提前226秒，不能称为秒级精确定位。站位、海拔、方向与太阳角等缺少真值，不评分。样本量仅1，不得推断总体准确率。
