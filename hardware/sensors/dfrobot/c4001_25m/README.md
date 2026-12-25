<!-- Generated from definition.yml; SHA-256: 3e247fbda13658bef3dbdd32ce4c2a69fed824aa9d853613c6e491ac7ad90138. Do not edit manually. -->
# DFRobot C4001 24 GHz mmWave presence and ranging radar (25 m)

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | dfrobot/c4001-25m |
| Schema version | 1.0.0 |
| Kind | module |
| Manufacturer | DFRobot |
| Legacy aliases | dfrobot_c4001_25m, SEN0609, C4001-25m |
| Named pin records | 5 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** digital_output, ground_reference, power_input, uart_rx, uart_tx

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| supply_voltage | documented | 3.3 V or 5 V | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| radar_frequency | documented | dimension: frequency; unit: GHz; rating kind: operating; value: 24 | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| modulation | documented | FMCW | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| operating_temperature | documented | dimension: temperature; unit: degC; rating kind: operating; min: -40; max: 85 | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| board_width | documented | dimension: length; unit: mm; rating kind: operating; value: 26 | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| board_length | documented | dimension: length; unit: mm; rating kind: operating; value: 30 | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| supply_option_3v3 | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| supply_option_5v | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| presence_detection_range | documented | dimension: length; unit: m; rating kind: maximum; max: 16 | [SEN0609 product specifications](https://www.dfrobot.com/product-2793.html) |
| motion_detection_range | documented | dimension: length; unit: m; rating kind: maximum; max: 25 | [SEN0609 product specifications](https://www.dfrobot.com/product-2793.html) |
| distance_measurement_range | documented | dimension: length; unit: m; rating kind: operating; min: 1.2; max: 25 | [SEN0609 product specifications](https://www.dfrobot.com/product-2793.html) |
| horizontal_fov | documented | dimension: angle; unit: deg; rating kind: operating; value: 100 | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| vertical_fov | documented | dimension: angle; unit: deg; rating kind: operating; value: 40 | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| uart_logic_thresholds | unknown | Supply options do not establish UART logic thresholds. | No source citation |
| speed_measurement_range | conflicting | Conflicting claims: dimension: speed; unit: m/s; rating kind: operating; min: 0.1; max: 3; dimension: speed; unit: m/s; rating kind: operating; min: 0.1; max: 10 | [SEN0609 C4001 25 m datasheet](https://dfimg.dfrobot.com/wiki/20522/SEN0609_gravity-c4001-24ghz-mmwave-human-presence-detection-sensor_datasheet_V1.pdf); [SEN0609 product specifications](https://www.dfrobot.com/product-2793.html) |
| i2c_exposure | conflicting | Conflicting claims: Reference describes UART and I2C.; UART and digital I/O.; VIN, GND, RX, TX and OUT. | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/); [SEN0609 product specifications](https://www.dfrobot.com/product-2793.html); [SEN0609 communication reference](https://wiki.dfrobot.com/sen0609/docs/20935) |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| uart | uart | Not specified | rx: RX; tx: TX | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| power | power | Not specified | supply: VIN; ground: GND | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| status | gpio | Not specified | out: OUT | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |

### uart

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| baud_rate | conflicting | Conflicting claims: dimension: data_rate; unit: bit/s; rating kind: nominal; value: 9600; dimension: data_rate; unit: bit/s; rating kind: nominal; value: 9600; Pages 2 and 13 give 9600. Page 4 gives 115200. | [SEN0609 C4001 25 m datasheet](https://dfimg.dfrobot.com/wiki/20522/SEN0609_gravity-c4001-24ghz-mmwave-human-presence-detection-sensor_datasheet_V1.pdf); [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/); [SEN0609 product specifications](https://www.dfrobot.com/product-2793.html) |
| framing | documented | 8N1, no flow control | [SEN0609 C4001 25 m datasheet](https://dfimg.dfrobot.com/wiki/20522/SEN0609_gravity-c4001-24ghz-mmwave-human-presence-detection-sensor_datasheet_V1.pdf) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| HEADER | module_header | 5 | Not specified | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VIN | Not specified | VIN |  | power_input |  |  | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| GND | Not specified | GND |  | ground_reference |  |  | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| RX | Not specified | RX |  | uart_rx |  |  | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| TX | Not specified | TX |  | uart_tx |  |  | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |
| OUT | Not specified | OUT |  | digital_output |  |  | [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/) |

## Constraints and known issues

### supply

**condition:** Use a documented supply option. Intermediate voltages are unspecified.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### configuration

**condition:** Stop sensing before parameter changes. Save the parameters and restart sensing to apply them.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [SEN0609 technical specifications and pinout](https://wiki.dfrobot.com/sen0609/)
- product: [SEN0609 product specifications](https://www.dfrobot.com/product-2793.html)
- protocol: [SEN0609 communication reference](https://wiki.dfrobot.com/sen0609/docs/20935)
- datasheet: [SEN0609 C4001 25 m datasheet](https://dfimg.dfrobot.com/wiki/20522/SEN0609_gravity-c4001-24ghz-mmwave-human-presence-detection-sensor_datasheet_V1.pdf)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
