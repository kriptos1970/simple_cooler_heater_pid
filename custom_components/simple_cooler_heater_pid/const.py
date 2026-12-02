# Modified from bvweerd/simple_pid_controller (Apache-2.0).
# Fork changes: cooling mode, output entity and Italian translation.
"""Constants for the PID Controller integration."""

DOMAIN = "simple_cooler_heater_pid"

CONF_NAME = "name"
DEFAULT_NAME = "Simple-Cooler-Heater"

CONF_SENSOR_ENTITY_ID = "sensor_entity_id"

CONF_INPUT_RANGE_MIN = "input_range_min"
CONF_INPUT_RANGE_MAX = "input_range_max"
CONF_OUTPUT_RANGE_MIN = "output_range_min"
CONF_OUTPUT_RANGE_MAX = "output_range_max"

DEFAULT_INPUT_RANGE_MIN = 0.0
DEFAULT_INPUT_RANGE_MAX = 100.0
DEFAULT_OUTPUT_RANGE_MIN = 0.0
DEFAULT_OUTPUT_RANGE_MAX = 100.0

CONF_OUTPUT_ENTITY = "Output Entity"
