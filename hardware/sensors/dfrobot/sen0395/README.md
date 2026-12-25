<!-- Generated from definition.yml; SHA-256: 9815185aedb3e2ec75942e47149f03f4d02fe4dc977618fc7068d71db8fe6098. Do not edit manually. -->
# DFRobot SEN0395 24 GHz mmWave human presence radar (9 m)

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | dfrobot/sen0395 |
| Schema version | 1.0.0 |
| Kind | module |
| Manufacturer | DFRobot |
| Legacy aliases | dfrobot_sen0395, SEN0395 |
| Named pin records | 8 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** digital_output, gpio, ground_reference, power_input, reserved, uart_rx, uart_tx

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| supply_voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 3.6; max: 5 | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| radar_frequency | documented | dimension: frequency; unit: GHz; rating kind: operating; value: 24 | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| modulation | documented | FMCW and CW | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| operating_temperature | documented | dimension: temperature; unit: degC; rating kind: operating; min: -40; max: 85 | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| board_width | documented | dimension: length; unit: mm; rating kind: operating; value: 24 | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| board_length | documented | dimension: length; unit: mm; rating kind: operating; value: 28 | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| working_current | documented | dimension: current; unit: mA; rating kind: operating; value: 90 | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| general_detection_range | documented | dimension: length; unit: m; rating kind: maximum; max: 9 | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| horizontal_fov | documented | dimension: angle; unit: deg; rating kind: operating; value: 100 | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| vertical_fov | documented | dimension: angle; unit: deg; rating kind: operating; value: 40 | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| equivalent_transmit_power | conflicting | Conflicting claims: 13–15 dBm; 9–12 dBm | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/); [SEN0395 product specifications](https://www.dfrobot.com/product-2282.html) |
| logic_thresholds | unknown | No guaranteed logic thresholds in the cited pin table. | No source citation |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| uart | uart | Not specified | rx: RX; tx: TX | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| power | power | Not specified | supply: VCC; ground: GND | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| status | gpio | Not specified | gpio1: GPIO1; gpio2: GPIO2 | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |

### uart

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| baud_rate | documented | dimension: data_rate; unit: bit/s; rating kind: nominal; value: 115200 | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| framing | documented | 8N1, no flow control | [SEN0395 communication reference](https://wiki.dfrobot.com/sen0395/docs/21398) |
| default_update_rate | documented | dimension: frequency; unit: Hz; rating kind: nominal; value: 1 | [SEN0395 communication reference](https://wiki.dfrobot.com/sen0395/docs/21398) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| HEADER | module_header | 8 | Not specified | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |

## Pin tables

### HEADER

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TX | 1 | UART Tx |  | uart_tx |  |  | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| RX | 2 | UART Rx |  | uart_rx |  |  | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| GPIO1 | 3 | GPIO1 |  | gpio |  |  | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| GPIO2 | 4 | GPIO2 |  | gpio, digital_output |  |  | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| GND | 5 | GND |  | ground_reference |  |  | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| VCC | 6 | VCC |  | power_input |  |  | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| NC7 | 7 | NC |  | reserved |  |  | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |
| NC8 | 8 | NC |  | reserved |  |  | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |

#### GPIO2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| default_output | documented | High when presence is detected, low otherwise. | [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/) |

## Constraints and known issues

### reserved

**condition:** Leave positions 7 and 8 floating.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### zones

**condition:** Configure up to four ordered, non-overlapping sensing segments.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [SEN0395 technical specifications and pinout](https://wiki.dfrobot.com/sen0395/)
- product: [SEN0395 product specifications](https://www.dfrobot.com/product-2282.html)
- protocol: [SEN0395 communication reference](https://wiki.dfrobot.com/sen0395/docs/21398)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
