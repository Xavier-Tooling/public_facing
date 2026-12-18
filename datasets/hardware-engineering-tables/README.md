# Hardware & Mechanical Engineering Reference Tables

AS568/JIS O-ring groove dimensions & elastomer compatibility, FCC Part 15 / CISPR 32 EMC limits, and PCB fab DRC / IPC-2221 constants.

## Files

| File | Bytes | Coverage |
| :--- | ---: | :--- |
| `oring_as568_jis_elastomers.json` | 14,039 | 47 AS568/JIS O-ring dash sizes and 8 elastomer compatibility profiles |
| `fcc_cispr_limits_v1.json` | 11,738 | 32 FCC Part 15 and CISPR 32 Class A/B radiated & conducted emission thresholds |
| `pcb_fab_presets.json` | 8,429 | 15 prototype PCB fab pricing/DRC presets and 8 IPC-2221 trace-width constants |

## Integrity Verification

```bash
python3 ../../scripts/verify_manifests.py
```

## Interactive Calculators

These tables power the free, browser-local calculators at [BenchRuler](https://benchruler.com/).

## License

MIT License — see [../../LICENSE](../../LICENSE). Provided for engineering estimation and reference.
