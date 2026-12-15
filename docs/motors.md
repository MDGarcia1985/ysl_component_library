# Selecting a motor from a source checkout

Use Python 3.11 or later with the dependencies in [pyproject.toml](../pyproject.toml).
From the checkout root set `$env:PYTHONPATH = "$PWD/src"` in PowerShell or
`export PYTHONPATH="$PWD/src"` in Bash. For another working directory, supply the
absolute checkout path to `--catalog`. This feature runs offline in the source CLI.
The archived package has a separate inventory.

## Example for YRS, an IDE or an agent

A 6 V drive needs a rear connector, nominal 50:1 gearing and at least 600 rpm
at no load. Discover the available terms, inspect the feedback board, then
resolve the matching item. Each invocation reads only the local catalog.

```sh
python -m ysl_components --catalog . motor validate
python -m ysl_components --catalog . motor facets
python -m ysl_components --catalog . motor parts encoders --id hall_12_cpr
python -m ysl_components --catalog . motor browse --voltage 6 --ratio 50 --feedback back --min-no-load-rpm 600 --format table
python -m ysl_components --catalog . motor build --family pololu/micro-metal-gearmotors --item 5186
python -m ysl_components --catalog . motor build --motor HPCB_6V --ratio 50 --feedback side --format yaml
```

The first selection yields #5186. Changing the connector to the side yields
#5187. Both use the same encoder board. Its 12 counts per motor revolution
multiply by 3344/65 to give about 617.354 counts per output revolution on
average. Preserve the exact fraction for odometry. The output includes
source pages, pin orientation, constraints, verification and the original IDs.

* Use JSON (the default) for automation. Run `motor browse --help` for all filters.
  Filters are conjunctive and case-sensitive. Bounds are inclusive. Unknown
  measurements cannot pass a bound. `--ratio` is nominal and `--voltage` is rated.
  `--feedback` selects an option ID (bare, extended, back or side here).
  `--encoder` selects the sensor technology. `--max-body-mm` excludes shaft
  projections. Check cable clearance separately.
* Browse reports the full count before applying `--limit`. Results sort by
  family and item as strings. Never treat the first result as a recommendation.
  Build accepts the same filters and requires exactly one match. Exit 3 means
  no match and 4 means ambiguous. Refine the constraints or report unresolved
  requirements. Treat any other nonzero exit as an error.
* Save the family, item and digest. The digest covers the base catalog digest
  and motor table paths and contents. If it changes between queries, repeat
  selection. Build writes to stdout and leaves the catalog unchanged.
* Compare like operating points. Pololu speed at no load has ±20% tolerance.
  Check loaded speed and torque at the same point, supply current, thermal
  duty and gearbox limits. Stall values are extrapolations. Peak efficiency,
  peak power and instantaneous gearbox limits cannot establish continuous
  torque. `--min-rated-torque-nm` only uses documented direct motor ratings.
  The Pololu family has no continuous output rating here. Report that gap
  when it matters. A missing graph or power value stays absent.

## Adding a manufacturer

Register a family following [CONTRIBUTING.md](../CONTRIBUTING.md) with
`kind: module`, `module.module_type: motor_family`, a named manufacturer,
common interfaces and cited sources. Keep a board intact. Describe its
exposed connections and operating requirements. A separately offered MCU
or driver IC can have its own definition. Never expand a board into its BOM.

Each [motor table](../schemas/motors/motor.schema.json) is a UTF-8
`*.motor.yml` file. The key is (family, section, record ID). Quote numeric IDs.
The manufacturer owns the explicit item list. No Cartesian product is inferred.

| Section | Role and references |
| --- | --- |
| motors | Technology, supply, motion and independent optional attributes |
| gearboxes | Mechanical reduction from the products of driven and driver tooth counts |
| encoders | Sensor board, measured axis, counting convention and electrical interface |
| options | Shaft or connector variant, optionally referencing an encoder |
| performance | Measurements for one motor and its gearbox when present, optionally specific to an option |
| items | Manufacturer item to motor, optional gearbox, option and performance IDs |

Store gearbox data under mechanical, encoders under sensors and the final
item map under actuators. Split tables by concern or board type. For example,
the two Pololu connector orientations each have a file and reference one
shared board. All references must stay in the declared family.

A synthetic direct-drive example uses two files. Its servo control, flux and
construction remain independently searchable.

```yaml
motor_schema: 1.0.0
family: example/direct
section: motors
records:
  disk:
    technology: brushless_dc
    supply: dc
    motion: rotary
    control: servo
    flux: axial
    construction: [pcb]
```

```yaml
motor_schema: 1.0.0
family: example/direct
section: items
records:
  D1: {motor: disk}
```

For a stepper use `technology: stepper` and add documented phase current,
step angle and holding torque. Use suffix units (A, mA, V, mm, rpm, Nm,
kgf_mm, pct). One kgf·mm equals 0.00980665 N·m. Omit unsupported values.
Where the schema permits it, use a namespaced term such as `x-example.new_drive`
or a scalar property under `extensions` such as
`example.mass: {value: 8, unit: g, source: datasheet-p2}`. Extensions carry
evidence and have no automatic effect on selection or arithmetic.

Run `python -B -m unittest discover -s tests -p test_motor_catalog.py` and
both `validate` and `motor validate` before review. Check the item map against
the manufacturer's table independently of schema validation.
