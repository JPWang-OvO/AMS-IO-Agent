#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import re
import sys
from pathlib import Path

repo_root = Path(__file__).parent.parent
sys.path.append(str(repo_root))

from src.app.layout.T28.skill_generator import SkillGeneratorT28


def _pin_labels(commands):
    text = "\n".join(commands)
    return re.findall(r'dbCreateLabel\(cv list\("[^"]+" "pin"\).*?"([^"]+)"', text)


def test_digital_power_bonding_label_uses_pin_connection_label():
    generator = SkillGeneratorT28({})
    pads = [{
        "name": "VIOL_B",
        "device": "PVDD1DGZ_V_G",
        "position": [670, 0],
        "orientation": "R0",
        "pin_connection": {
            "VDD": {"label": "VIOL"},
            "VSS": {"label": "GIOL"},
            "VDDPST": {"label": "VIOH"},
            "VSSPST": {"label": "GIOH"},
        },
    }]

    labels = _pin_labels(generator.generate_pin_labels_with_inner(
        pads, [], {"pad_height": 110, "process_node": "T28"}
    ))

    assert "VIOL" in labels
    assert "VIOL_B" not in labels


def test_analog_provider_bonding_and_core_labels_are_distinct():
    generator = SkillGeneratorT28({})
    pads = [{
        "name": "AVDD_L",
        "device": "PVDD3AC_H_G",
        "position": [0, 630],
        "orientation": "R270",
        "pin_connection": {
            "AVDD": {"label": "AVDD_CORE"},
            "TACVDD": {"label": "AVDD"},
            "TACVSS": {"label": "AVSS"},
            "VSS": {"label": "GIOL"},
        },
    }]

    labels = _pin_labels(generator.generate_pin_labels_with_inner(
        pads, [], {"pad_height": 110, "process_node": "T28"}
    ))

    assert "AVDD" in labels
    assert "AVDD_CORE" in labels
    assert "AVDD_L" not in labels
    assert "AVDD_L_CORE" not in labels

