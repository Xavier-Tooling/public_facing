# Xavier Tooling LLC — Open-Data Reference Tables & Storefront Index

Independent software studio in Erie, Pennsylvania. We build **670+ free, deterministic, browser-local calculators** across 8 vertical web hubs covering engineering, cloud FinOps, hardware fabrication, home energy, automotive towing, freight/3PL audits, and household statutory math.

Every tool runs locally in browser memory. No user files leave the device, no accounts are required, and no runtime AI guesses sit inside the math.

## Open-Data Reference Packages (MIT License)

Machine-readable, SHA-256 verified JSON tables (plus flat CSV mirrors in [`csv_mirrors/`](csv_mirrors/)) extracted directly from our production deterministic engines:

| Package | Datasets | Coverage | Interactive Hub |
| :--- | :---: | :--- | :--- |
| [`datasets/cloud-gpu-finops/`](datasets/cloud-gpu-finops/) | 3 JSON | GPU VRAM & roofline specs, cloud egress/storage tariffs, NACHA ACH return codes | [bytetobill.com](https://bytetobill.com/) |
| [`datasets/hardware-engineering-tables/`](datasets/hardware-engineering-tables/) | 3 JSON | AS568/JIS O-ring groove dimensions & elastomers, FCC/CISPR 32 EMC limits, PCB fab DRC & IPC-2221 constants | [benchruler.com](https://benchruler.com/) |
| [`datasets/home-energy-reference-data/`](datasets/home-energy-reference-data/) | 5 JSON | 50-state DSIRE/IRA electrification rebates, ASHRAE climate zones, DOE CCMS heat pumps, EIA TOU tariffs, EV dimensions | [walltowatt.com](https://walltowatt.com/) |
| [`datasets/automotive-towing-and-marine/`](datasets/automotive-towing-and-marine/) | 3 JSON | ABYC E-11 marine ampacity, EV tow vehicle specs, FHWA Bridge Formula B axle limits | [garageruler.com](https://garageruler.com/) |
| [`datasets/freight-and-3pl-benchmarks/`](datasets/freight-and-3pl-benchmarks/) | 3 JSON | US carrier zone tariffs, CRM seat/contact tier cliffs, e-commerce shipping presets | [feeleaks.com](https://feeleaks.com/) |
| [`datasets/travel-and-home-reference/`](datasets/travel-and-home-reference/) | 2 JSON | Airline carry-on overhead bin envelopes, reef aquarium salt mix chemistry | [everydayruler.com](https://everydayruler.com/) |
| [`datasets/trail-endurance-physics/`](datasets/trail-endurance-physics/) | 2 JSON | US rail-trail rolling resistance & grade registry, running shoe midsole foam physics | [trailphysics.com](https://trailphysics.com/) |
| [`datasets/household-statutory-tables/`](datasets/household-statutory-tables/) | 4 JSON | IRS Pub 15-T brackets & 402(g) limits, DOCSIS 3.1 modems, FDA contact lens clones, CMS DME rental rules | [wallettraps.com](https://wallettraps.com/) |

### Quick-Start Loaders (Python & JavaScript)

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/Xavier-Tooling/public_facing/main/csv_mirrors/cloud-gpu-finops__gpu_roofline_catalog.csv")
print(df.head())
```

```js
const url = "https://raw.githubusercontent.com/Xavier-Tooling/public_facing/main/datasets/home-energy-reference-data/doe_ccms_heat_pumps_v1.json";
const data = await fetch(url).then((r) => r.json());
console.log(data);
```

Verify all 25 dataset SHA-256 checksums or regenerate CSV mirrors locally:

```bash
python3 scripts/verify_manifests.py
python3 scripts/export_csv_mirrors.py
```

### Citation (BibTeX)

```bibtex
@dataset{xavier_tooling_open_data_2026,
  author    = {{Xavier Tooling LLC}},
  title     = {Xavier Tooling Deterministic Engineering, Energy & Statutory Reference Datasets},
  year      = {2026},
  publisher = {GitHub},
  url       = {https://github.com/Xavier-Tooling/public_facing},
  license   = {MIT}
}
```

## Live Storefront Portfolio (8 Hubs)

| Storefront | Domain | Focus | Machine Index |
| :--- | :--- | :--- | :--- |
| **BenchRuler** | [benchruler.com](https://benchruler.com/) | PCB CAM, Electronics, Studio Audio, RF & Lab Fabrication | [`llms.txt`](https://benchruler.com/llms.txt) |
| **ByteToBill** | [bytetobill.com](https://bytetobill.com/) | Cloud FinOps, GPU VRAM, Postgres & Developer Infrastructure | [`llms.txt`](https://bytetobill.com/llms.txt) |
| **WallToWatt** | [walltowatt.com](https://walltowatt.com/) | Home Solar, Electrical, HVAC, Wi-Fi & Appliance Physics | [`llms.txt`](https://walltowatt.com/llms.txt) |
| **FeeLeaks** | [feeleaks.com](https://feeleaks.com/) | B2B E-Commerce Fees, 3PL Shipping, SaaS & Payroll Audits | [`llms.txt`](https://feeleaks.com/llms.txt) |
| **TrailPhysics** | [trailphysics.com](https://trailphysics.com/) | Bike Fit, Gravel Gear, Golf, Trail & Endurance Telemetry | [`llms.txt`](https://trailphysics.com/llms.txt) |
| **GarageRuler** | [garageruler.com](https://garageruler.com/) | Automotive, EV Towing, Camper Van Solar & Marine Systems | [`llms.txt`](https://garageruler.com/llms.txt) |
| **WalletTraps** | [wallettraps.com](https://wallettraps.com/) | Household Statutory Cliffs, MVNO Tiers, Lab & Rx Audits | [`llms.txt`](https://wallettraps.com/llms.txt) |
| **EverydayRuler** | [everydayruler.com](https://everydayruler.com/) | Sleep Ergonomics, CPAP, Travel Fit, Reef & Kitchen Physics | [`llms.txt`](https://everydayruler.com/llms.txt) |

## Engineering & Verification Standards

- **Pure Client-Side Rules:** Strict TypeScript (`strict: true`) and WebWorker calculation modules grounded in public technical and statutory references (NEC, ASHRAE, IPC-2221, FCC/CISPR, FHWA, SAE, ABYC, IRS/FTC).
- **Privacy & Hosting:** Static edge delivery on Cloudflare Pages, strict Content Security Policy (`connect-src 'none'` on tool pages), cookieless aggregate analytics, and clear FTC 16 CFR Part 255 disclosures above affiliate links.

## Contact

- **Partnerships & Inquiries:** `partners@xaviertooling.com`
- **Entity:** Xavier Tooling LLC, 502 W 7th St, Ste 100, Erie, PA 16502
- **License:** MIT ([LICENSE](LICENSE))
