<!-- Generated from definition.yml; SHA-256: d9d9e38bd2d2f51fa223d28180f2a88628065b410b13f93d2e2999b1e1d4e108. Do not edit manually. -->
# Pixhawk 6C

[Catalog](../../../../docs/catalog.md) · [Hardware YAML](definition.yml)

This reference preserves documented and uncited source statements. Schema validation does not establish electrical compatibility or bench operation.

## Identity and capabilities

| Property | Value |
| --- | --- |
| ID | holybro/pixhawk-6c |
| Schema version | 1.0.0-draft.1 |
| Kind | board |
| Manufacturer | Holybro |
| Legacy aliases | holybro_pixhawk_6c |
| Named pin records | 113 |
| Interfaces | 22 |
| Verification | not_verified |

**Declared pin capabilities:** adc, can_bus, debug, gpio, ground, i2c, power, pwm, rc, rssi, uart, usb

**Family selectors:** variants standard_sensors, new_sensors, telem3_i2c4, early_i2c4

**Verification limits:** status not_verified. Source statements on this page are not bench verification.

## Component facts

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| max_input_voltage | documented | dimension: voltage; unit: V; rating kind: maximum; max: 6 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| usb_input_voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 4.75; max: 5.25 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| servo_rail_voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 0; max: 36 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| operating_temperature | documented | dimension: temperature; unit: degC; rating kind: operating; min: -25; max: 85 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| length | documented | dimension: length; unit: mm; rating kind: nominal; value: 84.8 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| width | documented | dimension: length; unit: mm; rating kind: nominal; value: 44 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| height | documented | dimension: length; unit: mm; rating kind: nominal; value: 12.4 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| aluminum_case_mass | unknown | Source reports 59.3 g; mass dimension is not supported by this schema. | No source citation |
| plastic_case_mass | unknown | Source reports 34.6 g; mass dimension is not supported by this schema. | No source citation |

## Processors

### fmu

**Model:** STM32H743

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| word_size | documented | dimension: resolution; unit: bit; rating kind: nominal; value: 32 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| clock | documented | dimension: frequency; unit: MHz; rating kind: nominal; value: 480 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| sram | documented | dimension: storage; unit: MB; rating kind: nominal; value: 1 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| memory | documented | dimension: storage; unit: MB; rating kind: nominal; value: 2 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |

### io

**Model:** STM32F103

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| word_size | documented | dimension: resolution; unit: bit; rating kind: nominal; value: 32 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| clock | documented | dimension: frequency; unit: MHz; rating kind: nominal; value: 72 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| sram | documented | dimension: storage; unit: kB; rating kind: nominal; value: 64 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |

## Variants

### standard_sensors

**Inherits:** Base component

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| imu_models | documented | ICM-42688-P and BMI088 (BMI055 discontinued) | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### new_sensors

**Inherits:** Base component

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| imu_models | documented | DSK320X and BMI423 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### telem3_i2c4

**Inherits:** Base component

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| serial_number_selector | documented | XXXX 001 XXXXXX | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### early_i2c4

**Inherits:** Base component

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| serial_number_selector | documented | XXXX XXX 20221100 and prior | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

## Onboard component inventory

| ID | Part | Role | Sources |
| --- | --- | --- | --- |
| mag | IST8310 | magnetometer | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |
| barometer | MS5611 | barometer | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification) |

## Power and electrical summary

## Interfaces

| ID | Type | Processor | Signal roles / pins | Sources |
| --- | --- | --- | --- | --- |
| power1 | power | Not specified | vcc: power1_1; ground: power1_5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power1_sense | adc | Not specified | current: power1_3; voltage: power1_4 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power2 | power | Not specified | vcc: power2_1; ground: power2_5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power2_sense | adc | Not specified | current: power2_3; voltage: power2_4 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem1 | uart | Not specified | tx: telem1_2; rx: telem1_3; cts: telem1_4; rts: telem1_5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem2 | uart | Not specified | tx: telem2_2; rx: telem2_3; cts: telem2_4; rts: telem2_5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem3 | uart | Not specified | tx: telem3_2; rx: telem3_3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps1_uart | uart | Not specified | tx: gps1_2; rx: gps1_3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps1_i2c | i2c | Not specified | scl: gps1_4; sda: gps1_5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps2_uart | uart | Not specified | tx: gps2_2; rx: gps2_3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps2_i2c | i2c | Not specified | scl: gps2_4; sda: gps2_5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| usb | usb | Not specified | dm: usb_2; dp: usb_3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| i2c | i2c | Not specified | scl: i2c_2; sda: i2c_3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| can1 | can_bus | Not specified | high: can1_2; low: can1_3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| can2 | can_bus | Not specified | high: can2_2; low: can2_3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| dsm | custom | Not specified | rx: dsm_3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| ppm_sbus_rc | custom | Not specified | rx: ppm_sbus_rc_2; rssi: ppm_sbus_rc_3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| sbus_out | custom | Not specified | tx: sbus_out_2 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_pwm | pwm | fmu | ch1: fmu_pwm_2; ch2: fmu_pwm_3; ch3: fmu_pwm_4; ch4: fmu_pwm_5; ch5: fmu_pwm_6; ch6: fmu_pwm_7; ch7: fmu_pwm_8; ch8: fmu_pwm_9 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_pwm | pwm | io | ch1: io_pwm_2; ch2: io_pwm_3; ch3: io_pwm_4; ch4: io_pwm_5; ch5: io_pwm_6; ch6: io_pwm_7; ch7: io_pwm_8; ch8: io_pwm_9 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_debug | debug | fmu | swdio: fmu_debug_4; swclk: fmu_debug_5; reset: fmu_debug_9 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_debug | debug | io | swdio: io_debug_4; swclk: io_debug_5; reset: io_debug_9; swo: io_debug_6 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### fmu_pwm

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| selectable_signal_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; values: 3.3, 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### io_pwm

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| selectable_signal_voltage | documented | dimension: voltage; unit: V; rating kind: nominal; values: 3.3, 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

## Connector summary

| ID | Type | Positions | Processor | Sources |
| --- | --- | --- | --- | --- |
| power1 | unspecified | 6 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power2 | unspecified | 6 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem1 | unspecified | 6 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem2 | unspecified | 6 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem3 | unspecified | 6 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps1 | unspecified | 10 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps2 | unspecified | 6 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| usb | unspecified | 4 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| i2c | unspecified | 4 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| can1 | unspecified | 4 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| can2 | unspecified | 4 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| dsm | JST-ZH | 3 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| ppm_sbus_rc | unspecified | 5 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| sbus_out | unspecified | 3 | Not specified | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_pwm | unspecified | 10 | fmu | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_pwm | unspecified | 10 | io | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_debug | JST-SH | 10 | fmu | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_debug | JST-SH | 10 | io | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| usb_c | USB-C | Not specified | Not specified | [Pixhawk 6C port illustration](https://2367252986-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FLIgtGDAvVGkCKGOJb1bR%2Fuploads%2FJQ7Q5YFg1sjt65XCdtnt%2FPixhawk6C%20Pinout.png?alt=media&token=a09fe20b-c339-4458-b680-0ad4111fdac3) |

### dsm

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| pitch | documented | dimension: length; unit: mm; rating kind: nominal; value: 1.5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### fmu_debug

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| pitch | documented | dimension: length; unit: mm; rating kind: nominal; value: 1 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### io_debug

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| pitch | documented | dimension: length; unit: mm; rating kind: nominal; value: 1 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

## Pin tables

### can1

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| can1_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| can1_2 | 2 | Not specified |  | can_bus |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| can1_3 | 3 | Not specified |  | can_bus |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| can1_4 | 4 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### can1_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### can1_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### can1_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### can1_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### can2

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| can2_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| can2_2 | 2 | Not specified |  | can_bus |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| can2_3 | 3 | Not specified |  | can_bus |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| can2_4 | 4 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### can2_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### can2_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### can2_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### can2_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### dsm

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dsm_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| dsm_2 | 2 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| dsm_3 | 3 | Not specified |  | rc |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### dsm_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### dsm_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### dsm_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### fmu_debug

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fmu_debug_1 | 1 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_debug_2 | 2 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_debug_3 | 3 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_debug_4 | 4 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_debug_5 | 5 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_debug_6 | 6 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_debug_7 | 7 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_debug_8 | 8 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_debug_9 | 9 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_debug_10 | 10 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_debug_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_debug_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_debug_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_debug_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_debug_5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_debug_6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_debug_7

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_debug_8

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_debug_9

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_debug_10

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### fmu_pwm

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fmu_pwm_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_pwm_2 | 2 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_pwm_3 | 3 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_pwm_4 | 4 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_pwm_5 | 5 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_pwm_6 | 6 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_pwm_7 | 7 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_pwm_8 | 8 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_pwm_9 | 9 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| fmu_pwm_10 | 10 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_pwm_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | unknown | Pin table leaves voltage blank; board servo rail rating is separate. | No source citation |

#### fmu_pwm_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_pwm_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_pwm_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_pwm_5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_pwm_6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_pwm_7

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_pwm_8

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_pwm_9

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### fmu_pwm_10

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### gps1

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| gps1_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps1_2 | 2 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps1_3 | 3 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps1_4 | 4 | Not specified |  | i2c |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps1_5 | 5 | Not specified |  | i2c |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps1_6 | 6 | Not specified |  | gpio |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps1_7 | 7 | Not specified |  | gpio |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps1_8 | 8 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps1_9 | 9 | Not specified |  | gpio |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps1_10 | 10 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps1_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps1_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps1_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps1_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps1_5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps1_6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps1_7

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps1_8

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps1_9

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: operating; min: 0; max: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps1_10

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### gps2

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| gps2_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps2_2 | 2 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps2_3 | 3 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps2_4 | 4 | Not specified |  | i2c |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps2_5 | 5 | Not specified |  | i2c |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| gps2_6 | 6 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps2_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps2_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps2_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps2_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps2_5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### gps2_6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### i2c

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| i2c_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| i2c_2 | 2 | Not specified |  | i2c |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| i2c_3 | 3 | Not specified |  | i2c |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| i2c_4 | 4 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### i2c_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### i2c_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### i2c_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### i2c_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### io_debug

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| io_debug_1 | 1 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_debug_2 | 2 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_debug_3 | 3 | Not specified |  |  |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_debug_4 | 4 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_debug_5 | 5 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_debug_6 | 6 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_debug_7 | 7 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_debug_8 | 8 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_debug_9 | 9 | Not specified |  | debug |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_debug_10 | 10 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_debug_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_debug_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_debug_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_debug_5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_debug_6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_debug_7

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_debug_8

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_debug_9

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_debug_10

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### io_pwm

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| io_pwm_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_pwm_2 | 2 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_pwm_3 | 3 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_pwm_4 | 4 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_pwm_5 | 5 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_pwm_6 | 6 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_pwm_7 | 7 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_pwm_8 | 8 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_pwm_9 | 9 | Not specified |  | pwm |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| io_pwm_10 | 10 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_pwm_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | unknown | Pin table leaves voltage blank; board servo rail rating is separate. | No source citation |

#### io_pwm_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_pwm_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_pwm_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_pwm_5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_pwm_6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_pwm_7

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_pwm_8

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_pwm_9

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### io_pwm_10

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### power1

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| power1_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power1_2 | 2 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power1_3 | 3 | Not specified |  | adc |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power1_4 | 4 | Not specified |  | adc |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power1_5 | 5 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power1_6 | 6 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### power1_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### power1_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### power1_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### power1_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### power1_5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### power1_6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### power2

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| power2_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power2_2 | 2 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power2_3 | 3 | Not specified |  | adc |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power2_4 | 4 | Not specified |  | adc |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power2_5 | 5 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| power2_6 | 6 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### power2_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### power2_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### power2_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### power2_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### power2_5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### power2_6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### ppm_sbus_rc

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ppm_sbus_rc_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| ppm_sbus_rc_2 | 2 | Not specified |  | rc |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| ppm_sbus_rc_3 | 3 | Not specified |  | rssi |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| ppm_sbus_rc_4 | 4 | Not specified |  |  |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| ppm_sbus_rc_5 | 5 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### ppm_sbus_rc_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### ppm_sbus_rc_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### ppm_sbus_rc_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### ppm_sbus_rc_5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### sbus_out

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sbus_out_1 | 1 | Not specified |  |  |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| sbus_out_2 | 2 | Not specified |  | rc |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| sbus_out_3 | 3 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### sbus_out_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### sbus_out_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### telem1

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| telem1_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem1_2 | 2 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem1_3 | 3 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem1_4 | 4 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem1_5 | 5 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem1_6 | 6 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem1_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem1_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem1_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem1_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem1_5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem1_6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### telem2

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| telem2_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem2_2 | 2 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem2_3 | 3 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem2_4 | 4 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem2_5 | 5 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem2_6 | 6 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem2_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem2_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem2_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem2_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem2_5

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem2_6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### telem3

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| telem3_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem3_2 | 2 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem3_3 | 3 | Not specified |  | uart |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem3_4 | 4 | Not specified |  |  |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem3_5 | 5 | Not specified |  |  |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| telem3_6 | 6 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem3_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem3_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem3_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### telem3_6

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### usb

| Pin | Position | Signal | Source function | Capabilities | Aliases | Shared with | Sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| usb_1 | 1 | Not specified |  | power |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| usb_2 | 2 | Not specified |  | usb |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| usb_3 | 3 | Not specified |  | usb |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| usb_4 | 4 | Not specified |  | ground |  |  | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### usb_1

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### usb_2

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### usb_3

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 3.3 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

#### usb_4

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| voltage | documented | dimension: voltage; unit: V; rating kind: nominal; value: 0 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

## Constraints and known issues

### telem1_gps2_current

**limit:** Combined output current limiter is 1.5 A.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| current_limit | documented | dimension: current; unit: A; rating kind: maximum; max: 1.5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

### other_ports_current

**limit:** All other ports combined output current limiter is 1.5 A; precise membership is not enumerated.

| Fact | Evidence state | Value / documented limits | Sources |
| --- | --- | --- | --- |
| current_limit | documented | dimension: current; unit: A; rating kind: maximum; max: 1.5 | [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |

## Sources

- manufacturer_spec: [Pixhawk 6C Technical Specification](https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification); snapshot 2026-12-03
- manufacturer_pinout: [Pixhawk 6C port illustration](https://2367252986-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FLIgtGDAvVGkCKGOJb1bR%2Fuploads%2FJQ7Q5YFg1sjt65XCdtnt%2FPixhawk6C%20Pinout.png?alt=media&token=a09fe20b-c339-4458-b680-0ad4111fdac3)
- manufacturer_ports: [Pixhawk 6C Ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports); snapshot 2026-12-03

Original source snapshots and the [migration field map](../../../../docs/evidence/migration-2026-11-19/field-map.json) preserve historical context. No unresolved source claim was silently corrected.

See [source limitations](sources/README.md) for inherited missing images/site-relative links.
