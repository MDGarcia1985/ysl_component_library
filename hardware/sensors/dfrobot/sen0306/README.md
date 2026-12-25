<!-- Generated from definition.yml; SHA-256: 79e3e1f27176ab19b6778ce668988d158150b07c70295b2216a987d609fb9846. Do not edit manually. -->
# DFRobot SEN0306 24 GHz mmWave distance and spectrum radar

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | dfrobot/sen0306 |
| Schema version | 1.0.0 |
| Kind | module |
| Manufacturer | DFRobot |
| Legacy aliases | dfrobot_sen0306, SEN0306 |
| Named pin records | 6 |
| Interfaces | 2 |
| Verification | not_verified |

**Declared pin capabilities:** ground_reference, mode_select, power_input, power_output, reserved, uart_tx

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| supply_voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 4; max: 8 | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| radar_frequency | documented | dimension: frequency; unit: GHz; rating kind: operating; value: 24 | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| modulation | documented | FMCW | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| operating_temperature | documented | dimension: temperature; unit: degC; rating kind: operating; min: 0; max: 70 | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| board_width | documented | dimension: length; unit: mm; rating kind: operating; value: 34 | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| board_length | documented | dimension: length; unit: mm; rating kind: operating; value: 44 | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| board_height | documented | dimension: length; unit: mm; rating kind: operating; value: 5 | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| input_current | documented | Greater than 100 mA | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| distance_measurement_range | documented | dimension: length; unit: m; rating kind: operating; min: 0.5; max: 20 | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| range_resolution | documented | dimension: length; unit: m; rating kind: resolution; value: 0.01 | [SEN0306 product specifications](https://www.dfrobot.com/product-1882.html) |
| distance_accuracy | documented | ±0.1 m | [SEN0306 product specifications](https://www.dfrobot.com/product-1882.html) |
| update_rate | documented | dimension: frequency; unit: Hz; rating kind: operating; value: 10 | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| horizontal_half_power_beamwidth | documented | dimension: angle; unit: deg; rating kind: operating; value: 78; conditions: -3 dB | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| vertical_half_power_beamwidth | documented | dimension: angle; unit: deg; rating kind: operating; value: 23; conditions: -3 dB | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| storage_temperature | conflicting | Conflicting claims: dimension: temperature; unit: degC; rating kind: operating; min: -40; max: 80; dimension: temperature; unit: degC; rating kind: operating; min: -40; max: 85 | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/); [SEN0306 product specifications](https://www.dfrobot.com/product-1882.html) |
| transmit_power | documented | 6 dBm, maximum 10 dBm | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| uart | uart | Not specified | tx: TX | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| power | power | Not specified | supply: VIN; ground: GND; auxiliary: AUX | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |

### uart

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| baud_rate | documented | dimension: data_rate; unit: bit/s; rating kind: nominal; value: 57600 | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| framing | documented | 8N1 | [SEN0306 communication reference](https://wiki.dfrobot.com/sen0306/docs/20390) |
| logic_level | documented | 3.3 V TTL | [SEN0306 product specifications](https://www.dfrobot.com/product-1882.html) |
| spectral_lines | documented | dimension: count; unit: count; rating kind: nominal; value: 126; conditions: MODE grounded | [SEN0306 communication reference](https://wiki.dfrobot.com/sen0306/docs/20390) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| HEADER | module_header | 6 | Not specified | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |

## Pin tables

### HEADER

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VIN | 1 | VIN |  | power_input |  |  | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| GND | 2 | GND |  | ground_reference |  |  | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| AUX | 3 | AUX |  | power_output |  |  | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| TX | 4 | TX |  | uart_tx |  |  | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| RX | 5 | RX |  | reserved |  |  | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| MODE | 6 | MODE |  | mode_select |  |  | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |

#### AUX

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |
| current_limit | documented | dimension: current; unit: mA; rating kind: maximum; max: 100 | [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/) |

## Constraints and known issues

### mode

**condition:** Float pin 6 for distance alone or ground it to include spectral amplitudes. Pin 5 is reserved.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [SEN0306 technical specifications and pinout](https://wiki.dfrobot.com/sen0306/)
- product: [SEN0306 product specifications](https://www.dfrobot.com/product-1882.html)
- protocol: [SEN0306 communication reference](https://wiki.dfrobot.com/sen0306/docs/20390)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
