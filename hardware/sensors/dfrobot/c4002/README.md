<!-- Generated from definition.yml; SHA-256: ee63c6b3e9bf049317e6df7a390ac525e85a8d3c72427748820180e44321f0fb. Do not edit manually. -->
# DFRobot Fermion C4002 24 GHz mmWave presence radar

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | dfrobot/c4002 |
| Schema version | 1.0.0 |
| Kind | module |
| Manufacturer | DFRobot |
| Legacy aliases | dfrobot_c4002, SEN0691, C4002 |
| Named pin records | 5 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** digital_output, ground_reference, power_input, uart_rx, uart_tx

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| supply_voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 3.6; max: 5.5 | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| radar_frequency | documented | dimension: frequency; unit: GHz; rating kind: operating; min: 24; max: 24.25 | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| motion_detection_range | documented | dimension: length; unit: m; rating kind: maximum; max: 11 | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/); [SEN0691 product specifications](https://www.dfrobot.com/product-3081.html) |
| static_detection_range | conflicting | Conflicting claims: dimension: length; unit: m; rating kind: maximum; max: 10; dimension: length; unit: m; rating kind: maximum; max: 11 | [DFRobot C4002 manufacturer interface reference](https://github.com/DFRobot/DFRobot_C4002); [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/); [SEN0691 product specifications](https://www.dfrobot.com/product-3081.html) |
| horizontal_fov | documented | dimension: angle; unit: deg; rating kind: operating; value: 120 | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| vertical_fov | documented | dimension: angle; unit: deg; rating kind: operating; value: 120 | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| light_detection_range | documented | 0–50 lux | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| operating_temperature | documented | dimension: temperature; unit: degC; rating kind: operating; min: -20; max: 85 | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| board_width | documented | dimension: length; unit: mm; rating kind: operating; value: 22 | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| board_length | documented | dimension: length; unit: mm; rating kind: operating; value: 26 | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| gate_resolution_coarse | documented | dimension: length; unit: cm; rating kind: resolution; value: 80 | [C4002 range gate configuration](https://wiki.dfrobot.com/sen0691/docs/23398) |
| gate_resolution_fine | documented | dimension: length; unit: cm; rating kind: resolution; value: 20 | [C4002 range gate configuration](https://wiki.dfrobot.com/sen0691/docs/23398) |
| measurement_outputs | documented | Motion, micromotion/static presence and configurable range-gate information. | [DFRobot C4002 manufacturer interface reference](https://github.com/DFRobot/DFRobot_C4002) |
| vital_sign_measurement | unknown | No calibrated respiration or heart-rate output documented. | No source citation |
| uart_and_out_logic_levels | unknown | Verify logic thresholds before connecting; the supply voltage does not establish IO tolerance. | No source citation |
| gate_count_coarse | documented | dimension: count; unit: count; rating kind: maximum; max: 15 | [C4002 range gate configuration](https://wiki.dfrobot.com/sen0691/docs/23398) |
| gate_span_coarse | documented | dimension: length; unit: m; rating kind: maximum; max: 11.6; conditions: Configuration span only. Detection range depends on the target. | [C4002 range gate configuration](https://wiki.dfrobot.com/sen0691/docs/23398) |
| gate_count_fine | documented | dimension: count; unit: count; rating kind: maximum; max: 25 | [C4002 range gate configuration](https://wiki.dfrobot.com/sen0691/docs/23398) |
| gate_span_fine | documented | dimension: length; unit: m; rating kind: maximum; max: 4.9; conditions: Configuration span only. Detection range depends on the target. | [C4002 range gate configuration](https://wiki.dfrobot.com/sen0691/docs/23398) |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| uart | uart | Not specified | rx: RX; tx: TX | [C4002 UART configuration](https://wiki.dfrobot.com/sen0691/docs/23478) |
| power | power | Not specified | supply: VIN; ground: GND | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| status | gpio | Not specified | out: OUT | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |

### uart

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| baud_rate | documented | dimension: data_rate; unit: bit/s; rating kind: nominal; value: 115200 | [C4002 UART configuration](https://wiki.dfrobot.com/sen0691/docs/23478) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| HEADER | module_header | 5 | Not specified | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VIN | Not specified | VIN |  | power_input |  |  | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| GND | Not specified | GND |  | ground_reference |  |  | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| RX | Not specified | RX |  | uart_rx |  |  | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| TX | Not specified | TX |  | uart_tx |  |  | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |
| OUT | Not specified | OUT |  | digital_output |  |  | [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/) |

## Constraints and known issues

### range_conflict

**source_conflict:** Static detection range conflicts across manufacturer documentation; use revision-specific verification.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### vital_sign_use

**warning:** Do not infer calibrated vital-sign data from stationary presence detection.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [C4002 SEN0691 specifications and pinout](https://wiki.dfrobot.com/sen0691/)
- protocol: [C4002 UART configuration](https://wiki.dfrobot.com/sen0691/docs/23478)
- gates: [C4002 range gate configuration](https://wiki.dfrobot.com/sen0691/docs/23398)
- library: [DFRobot C4002 manufacturer interface reference](https://github.com/DFRobot/DFRobot_C4002)
- product: [SEN0691 product specifications](https://www.dfrobot.com/product-3081.html)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
