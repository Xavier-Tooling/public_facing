# Cloud, GPU & FinOps Reference Datasets

GPU VRAM/roofline specs, cloud egress & object-storage tariffs, and NACHA ACH SEC & return codes.

## Files

| File | Bytes | Coverage |
| :--- | ---: | :--- |
| `gpu_roofline_catalog.json` | 12,330 | 24 GPU hardware roofline records (VRAM, memory bandwidth, FP16/FP8 compute, TDP) |
| `cloud_egress_storage_tariffs.json` | 9,617 | 24 cloud egress and object storage pricing tier records |
| `nacha_sec_and_return_codes.json` | 16,938 | 51 NACHA ACH SEC and R01-R85 return code definitions |

## Integrity Verification

```bash
python3 ../../scripts/verify_manifests.py
```

## Interactive Calculators

These tables power the free, browser-local calculators at [ByteToBill](https://bytetobill.com/).

## License

MIT License — see [../../LICENSE](../../LICENSE). Provided for engineering estimation and reference.
