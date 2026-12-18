# Home Energy & Electrification Reference Data

50-state DSIRE/IRA electrification rebates, ASHRAE climate zones, DOE CCMS cold-climate heat pumps, EIA TOU tariffs, and EV garage dimensions.

## Files

| File | Bytes | Coverage |
| :--- | ---: | :--- |
| `dsire_ira_rebates_50state.json` | 18,229 | 51 US state and DC DSIRE/IRA HEEHRA and state electrification rebate rules |
| `ashrae_climate_zones.json` | 1,572 | ASHRAE climate zone 99% winter / 1% summer design temps and IRC R702 ratios |
| `doe_ccms_heat_pumps_v1.json` | 2,000 | DOE CCMS cold-climate heat pump SEER2/HSPF2 and COP performance curves (47F/17F/5F) |
| `eia_openei_tariffs.json` | 4,488 | EIA/OpenEI residential time-of-use utility tariff schedules |
| `ev_vehicle_dimensions.json` | 2,767 | EV body width, mirror span, door-swing clearance, and charge-port geometry |

## Integrity Verification

```bash
python3 ../../scripts/verify_manifests.py
```

## Interactive Calculators

These tables power the free, browser-local calculators at [WallToWatt](https://walltowatt.com/).

## License

MIT License — see [../../LICENSE](../../LICENSE). Provided for engineering estimation and reference.
