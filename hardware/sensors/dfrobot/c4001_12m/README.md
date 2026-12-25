<!-- Generated from definition.yml; SHA-256: 78ce3486b13d93627a63a0e9e7687251ffa5f8cc07f2ba391f99aef1b17db42a. Do not edit manually. -->
# DFRobot Gravity C4001 24 GHz mmWave presence and ranging radar (12 m)

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | dfrobot/c4001-12m |
| Schema version | 1.0.0 |
| Kind | module |
| Manufacturer | DFRobot |
| Legacy aliases | dfrobot_c4001_12m, SEN0610, C4001-12m |
| Named pin records | 4 |
| Interfaces | 3 |
| Verification | not_verified |

**Declared pin capabilities:** ground_reference, i2c_scl, i2c_sda, power_input, uart_rx, uart_tx

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| supply_voltage | documented | 3.3 V or 5 V | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| radar_frequency | documented | dimension: frequency; unit: GHz; rating kind: operating; value: 24 | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| modulation | documented | FMCW | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| operating_temperature | documented | dimension: temperature; unit: degC; rating kind: operating; min: -40; max: 85 | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| board_width | documented | dimension: length; unit: mm; rating kind: operating; value: 22 | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| board_length | documented | dimension: length; unit: mm; rating kind: operating; value: 30 | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| supply_option_3v3 | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| supply_option_5v | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| presence_detection_range | documented | dimension: length; unit: m; rating kind: maximum; max: 8 | [SEN0610 product specifications](https://www.dfrobot.com/product-2795.html) |
| motion_detection_range | documented | dimension: length; unit: m; rating kind: maximum; max: 12 | [SEN0610 product specifications](https://www.dfrobot.com/product-2795.html) |
| distance_measurement_range | documented | dimension: length; unit: m; rating kind: operating; min: 1.2; max: 12 | [SEN0610 product specifications](https://www.dfrobot.com/product-2795.html) |
| horizontal_fov | documented | dimension: angle; unit: deg; rating kind: operating; value: 100 | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| vertical_fov | documented | dimension: angle; unit: deg; rating kind: operating; value: 80 | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| uart_logic_thresholds | unknown | Supply options do not establish UART logic thresholds. | No source citation |
| speed_measurement_range | documented | dimension: speed; unit: m/s; rating kind: operating; min: 0.1; max: 10 | [SEN0610 product specifications](https://www.dfrobot.com/product-2795.html) |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| uart | uart | Not specified | rx: C_R; tx: D_T | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| power | power | Not specified | supply: VIN; ground: GND | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| i2c | i2c | Not specified | scl: C_R; sda: D_T | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |

### uart

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| baud_rate | documented | dimension: data_rate; unit: bit/s; rating kind: nominal; value: 9600 | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |

### i2c

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| address_options | documented | 0x2A or 0x2B | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/); [SEN0610 communication reference](https://wiki.dfrobot.com/sen0610/docs/20949) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| HEADER | gravity_ph2.0 | 4 | Not specified | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/); [SEN0610 product specifications](https://www.dfrobot.com/product-2795.html) |

## Pin tables

### Unnumbered or logical board connections

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VIN | Not specified | + |  | power_input | + |  | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| GND | Not specified | - |  | ground_reference | - |  | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| C_R | Not specified | C/R |  | i2c_scl, uart_rx | C/R, SCL, RX |  | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |
| D_T | Not specified | D/T |  | i2c_sda, uart_tx | D/T, SDA, TX |  | [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/) |

## Constraints and known issues

### supply

**condition:** Use a documented supply option. Intermediate voltages are unspecified.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

### shared_bus

**exclusion:** Select I2C or UART. Both use the same two signal contacts.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |

## Sources

- manual: [SEN0610 technical specifications and pinout](https://wiki.dfrobot.com/sen0610/)
- product: [SEN0610 product specifications](https://www.dfrobot.com/product-2795.html)
- protocol: [SEN0610 communication reference](https://wiki.dfrobot.com/sen0610/docs/20949)

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.
