# GeoChronos benchmark protocol / 标准化测试与评分 v1.0

## Isolation / 隔离

- Use a consented public-scene image. A separate custodian sanitizes and renames it, records its SHA-256, and retains the reference offline. Remove EXIF, XMP, IPTC, embedded thumbnails, GPS, filenames and identifying visual details; review the new pixel file. Preserve non-identifying evidence and disclose any visual masking.
- 独立保管人留存原件与真值，预测端仅见无线索文件名的脱敏像素和所选版本的提示词。开启新会话并禁用记忆、历史、画像、上传时间及其他无关先验；禁止反搜原图、原帖或作者。允许合法的独立公共参考资料。不得用已揭晓案例做盲测。
- Before reveal, record one final answer, model/provider/version (or unknown), prompt version, tool capabilities, elapsed time, declared uncertainty, and a record of evidence and unavailable checks. Hash or timestamp the locked result in an independent log. Never replace it with a nearer candidate.
- 揭晓后才允许使用真值元数据；评分端与推断端分离。真值缺失、来源不可靠或只有粗略精度时标为 unknown/approximate，不补造数据。

## Primary metrics / 主指标

| Metric | Definition |
|---|---|
| Geographic error (m) | Haversine great-circle distance, mean Earth radius 6,371,008.8 m. Approximate reference coordinates yield an approximate error. |
| Date error (days) | Absolute calendar-date difference in the reported local dates. |
| Time-of-day error (s) | Shortest circular distance between local clock times; separate from date and full instant. |
| Full instant error (s) | Absolute UTC timestamp difference including date and explicit offset. Signed delta = prediction minus reference. |
| Focal length error (mm) | Absolute difference of 35mm-equivalent focal lengths, if known. |
| Place matches | Compare country, region, city, landmark with predeclared canonical names. No partial credit without predefined rules. |
| Interval coverage | Compare locked claimed location/time intervals with actual errors; approximation may make a borderline result indeterminate. |

### Standard scorecard (predeclared thresholds) / 标准化成绩卡

No arbitrary combined percentage. Report independent pass/fail/unknown at distance thresholds 10 m / 100 m / 1 km / 10 km; calendar thresholds 0 / 1 / 7 days; full instant thresholds 1 / 60 / 300 / 3600 s. Report denominators, missing values and sample size. When reference coordinates are approximate, mark thresholds provisional. These are evaluation bands, not accuracy claims.

For a future dataset, report median and 90th percentile distance and time error, exact date match rate, landmark accuracy, threshold coverage, and confidence interval coverage separately, with failures and abstentions visible. Use preselected diverse locations, weather, dates, angles and device types. Compare a plain image-only baseline against the identical image plus V5.1 and V5.2 in separate runs; avoid test-set leakage. Publish all runs, not just successes.

## JSON format

The included case.json demonstrates required fields: prediction/reference each contain coordinates (nullable), timestamp in ISO 8601 with explicit numeric offset (nullable), focal_length_mm (nullable), and optionally place names. Coordinates use decimal-degree latitude/longitude. Reference coordinate provenance and precision are mandatory descriptions. Missing values are null, never zero. A separate locked answer is the source of record.

Case photo and answer have both been revealed; future blind evaluation must use held-out material.
