"""MyoFLAME: muscle activations and muscle-driven skin for FLAME."""
from .io import load_action_units, load_expressions, load_muscle_definitions, save_obj
from .jaw import JawCalibrationMap, JawMuscleLaw
from .model import MyoFLAME, MyoFLAMEOutput

__version__ = "1.0.1"
__all__ = ["MyoFLAME", "MyoFLAMEOutput", "JawCalibrationMap", "JawMuscleLaw", "load_expressions",
           "load_action_units", "load_muscle_definitions", "save_obj", "__version__"]
