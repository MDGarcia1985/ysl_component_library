<!-- Generated from definition.yml; SHA-256: 5db95dba7ff30f5d26233fa880d0d08f8efe1d625f6cabd05925fe114144d292. Do not edit manually. -->
# DFRobot SEN0557 LD2410 24 GHz mmWave human presence radar (6 m)

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | dfrobot/ld2410 |
| Schema version | 1.0.0 |
| Kind | module |
| Manufacturer | DFRobot |
| Legacy aliases | dfrobot_ld2410, SEN0557, LD2410 |
| Named pin records | 5 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** digital_output, ground_reference, power_input, uart_rx, uart_tx

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| supply_voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 5; max: 12; nominal: 5 | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| radar_frequency | documented | dimension: frequency; unit: GHz; rating kind: operating; min: 24; max: 24.25 | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| modulation | documented | FMCW | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| operating_temperature | documented | dimension: temperature; unit: degC; rating kind: operating; min: -40; max: 85 | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| board_width | documented | dimension: length; unit: mm; rating kind: operating; value: 7 | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| board_length | documented | dimension: length; unit: mm; rating kind: operating; value: 35 | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| average_current | documented | dimension: current; unit: mA; rating kind: operating; value: 80; conditions: Average | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| general_detection_range | documented | dimension: length; unit: m; rating kind: operating; min: 0.75; max: 6 | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| blind_zone | documented | dimension: length; unit: m; rating kind: operating; value: 0.3; conditions: Manufacturer measurement | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| detection_angle | documented | dimension: angle; unit: deg; rating kind: operating; min: -60; max: 60 | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| distance_resolution | documented | dimension: length; unit: m; rating kind: resolution; value: 0.75 | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| sweep_bandwidth | documented | dimension: frequency; unit: MHz; rating kind: operating; value: 250 | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| io_level | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| gate_selection | documented | dimension: count; unit: count; rating kind: operating; min: 1; max: 8; conditions: Independent maximum gate indices for moving and static targets. | [LD2410 serial protocol and configuration guide](https://dfimg.dfrobot.com/nobody/wiki/3b1c7de28d8343b114c3ab6057f817e2.pdf) |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| uart | uart | Not specified | rx: RX; tx: TX | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| power | power | Not specified | supply: VCC; ground: GND | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| status | gpio | Not specified | out: OUT | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |

### uart

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| baud_rate | documented | dimension: data_rate; unit: bit/s; rating kind: nominal; value: 57600 | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| HEADER | sh_1.27mm | 5 | Not specified | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| OUT | Not specified | OUT |  | digital_output |  |  | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| TX | Not specified | UART_Tx |  | uart_tx | UART_Tx |  | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| RX | Not specified | UART_Rx |  | uart_rx | UART_Rx |  | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| GND | Not specified | GND |  | ground_reference |  |  | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| VCC | Not specified | VCC |  | power_input |  |  | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |

#### OUT

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| wire_color | documented | blue | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |
| presence_level | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |

#### TX

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| wire_color | documented | green | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |

#### RX

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| wire_color | documented | yellow | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |

#### GND

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| wire_color | documented | black | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |

#### VCC

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| wire_color | documented | red | [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/) |

## Constraints and known issues

### supply

**warning:** The SEN0557 specifications list 5–12 V. The linked LD2410 guide calls for 5 V with supply capacity above 200 mA. Use 5 V until the exact assembly is confirmed.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### pinout

**source_conflict:** Use the SKU wire colors. The protocol PDF repeats TX for two contacts, so physical positions are left unassigned.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [SEN0557 technical specifications and pinout](https://wiki.dfrobot.com/sen0557/)
- product: [SEN0557 product specifications](https://www.dfrobot.com/product-2648.html)
- protocol: [SEN0557 communication reference](https://wiki.dfrobot.com/sen0557/docs/19746)
- guide: [LD2410 serial protocol and configuration guide](https://dfimg.dfrobot.com/nobody/wiki/3b1c7de28d8343b114c3ab6057f817e2.pdf)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
