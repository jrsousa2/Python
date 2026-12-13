# COMBINED COLOR GRADING CORRECTIONS
# Tint, Temperature, Lift, Gamma, Gain, Offset
# Hue vs Hue, Hue vs Saturation, RGB Curves
# TOTAL: 300 IMAGES

import cv2
import numpy as np
import PyOpenColorIO as ocio
import pandas as pd

from pathlib import Path
from itertools import product

# --------------------------------------------------
# USER SETTINGS
# --------------------------------------------------

INPUT = Path(r"D:\Videos\Xuxa\Input-rand\frame_0021.png")

OUTPUT = Path(r"D:\Videos\Xuxa\Combined2")

OUTPUT.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# RGB CURVE COMBINATIONS (3)
# --------------------------------------------------

RGB_COMBOS = [
    (0.08, -0.08, -0.08),
    (0.08, -0.08, 0.0),
    (0.08, -0.08, 0.08) ]


# --------------------------------------------------
# TINT / TEMPERATURE / GRADING COMBINATIONS (5)
# --------------------------------------------------

TINT_COMBOS = [
    (-0.120, 0.080, -0.025, 1.100, 1.000, 0.000),
    (-0.060, 0.000,  0.000, 1.000, 1.000, 0.000),
    (-0.060, 0.080,  0.000, 1.000, 1.000, 0.000),
    ( 0.000, 0.080,  0.000, 0.900, 1.000, -0.015),
    ( 0.060, 0.000,  0.000, 0.900, 1.000, -0.015)
]


# --------------------------------------------------
# HUE VS HUE (5)
# --------------------------------------------------

HUE_SHIFT = [-8, -4, 0, 4, 8]


# --------------------------------------------------
# HUE VS SATURATION (4)
# --------------------------------------------------

GREEN_SAT = [0.0, 0.15, 0.30, 0.45]


# --------------------------------------------------
# GREEN SELECTION
# --------------------------------------------------

GREEN_CENTER = 60
GREEN_WIDTH = 18


# --------------------------------------------------
# LOAD ORIGINAL FRAME
# --------------------------------------------------

image = cv2.imread(str(INPUT), cv2.IMREAD_COLOR)

if image is None:
    raise FileNotFoundError(INPUT)

original = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


# --------------------------------------------------
# OCIO GRADING ENGINE
# --------------------------------------------------

config = ocio.Config.CreateRaw()


def grade_ocio(rgb, lift, gamma, gain, offset):

    style = ocio.GRADING_VIDEO
    values = ocio.GradingPrimary(style)

    values.lift = ocio.GradingRGBM(
        lift, lift, lift, 0.0
    )

    values.gamma = ocio.GradingRGBM(
        gamma, gamma, gamma, 1.0
    )

    values.gain = ocio.GradingRGBM(
        gain, gain, gain, 1.0
    )

    values.offset = ocio.GradingRGBM(
        offset, offset, offset, 0.0
    )

    transform = ocio.GradingPrimaryTransform(
        values, style
    )

    processor = config.getProcessor(transform)
    cpu = processor.getDefaultCPUProcessor()

    result = np.ascontiguousarray(
        rgb.copy(), dtype=np.float32
    )

    height, width = result.shape[:2]

    desc = ocio.PackedImageDesc(
        result, width, height, 3
    )

    cpu.apply(desc)

    return result

# --------------------------------------------------
# TEMPERATURE AND TINT
# --------------------------------------------------

def apply_temp_tint(rgb, temperature, tint):

    result = rgb.copy()

    # Temperature: blue <-> yellow
    result[:, :, 0] *= (1.0 + temperature)
    result[:, :, 2] *= (1.0 - temperature)

    # Tint: green <-> magenta
    result[:, :, 0] *= (1.0 + tint)
    result[:, :, 1] *= (1.0 - tint)
    result[:, :, 2] *= (1.0 + tint)

    return result

# --------------------------------------------------
# GREEN SELECTION MASK
# --------------------------------------------------

def green_mask(hsv):

    hue = hsv[:, :, 0].astype(np.float32)

    distance = np.abs(hue - GREEN_CENTER)
    distance = np.minimum(distance, 180.0 - distance)

    mask = np.clip(
        1.0 - distance / GREEN_WIDTH,
        0.0, 1.0
    )

    return mask ** 2

# --------------------------------------------------
# HUE VS HUE
# --------------------------------------------------

def apply_hue_vs_hue(rgb, shift):

    hsv = cv2.cvtColor(
        rgb, cv2.COLOR_RGB2HSV
    )

    mask = green_mask(hsv)

    hue = hsv[:, :, 0].astype(np.float32)

    hue += (shift / 2.0) * mask

    hsv[:, :, 0] = np.mod(
        hue, 180
    ).astype(np.uint8)

    return cv2.cvtColor(
        hsv, cv2.COLOR_HSV2RGB
    )

# --------------------------------------------------
# HUE VS SATURATION
# --------------------------------------------------

def apply_hue_vs_saturation(rgb, reduction):

    hsv = cv2.cvtColor(
        rgb, cv2.COLOR_RGB2HSV
    )

    mask = green_mask(hsv)

    saturation = hsv[:, :, 1].astype(np.float32)

    saturation *= (
        1.0 - reduction * mask
    )

    hsv[:, :, 1] = np.clip(
        saturation, 0, 255
    ).astype(np.uint8)

    return cv2.cvtColor(
        hsv, cv2.COLOR_HSV2RGB
    )


# --------------------------------------------------
# RGB CURVES
# --------------------------------------------------

def apply_rgb_curves(rgb, red, green, blue):

    result = rgb.astype(np.float32) / 255.0

    for channel, strength in enumerate(
        [red, green, blue]
    ):

        x = result[:, :, channel]

        result[:, :, channel] = (
            x + strength * 4.0 * x * (1.0 - x)
        )

    return np.clip(
        result * 255.0, 0, 255
    ).astype(np.uint8)


# --------------------------------------------------
# GENERATE ALL COMBINATIONS
# --------------------------------------------------

records = []

parameters = product(RGB_COMBOS, TINT_COMBOS, HUE_SHIFT, GREEN_SAT)

for number, (
    (red, green, blue),
    (tint, temp, lift, gamma, gain, offset),
    shift,
    reduction
) in enumerate(parameters, start=1):

    # Tint and Temperature
    result = original.astype(np.float32) / 255.0

    result = apply_temp_tint(
        result, temp, tint
    )

    # Lift, Gamma, Gain and Offset
    result = grade_ocio(
        result, lift, gamma, gain, offset
    )

    result = np.clip(result, 0.0, 1.0)

    result = (result * 255.0).astype(np.uint8)

    # Hue vs Hue
    result = apply_hue_vs_hue(
        result, shift
    )

    # Hue vs Saturation
    result = apply_hue_vs_saturation(
        result, reduction
    )

    # RGB Curves
    result = apply_rgb_curves(
        result, red, green, blue
    )

    # Save image
    filename = f"Test_{number:03d}.png"

    output_bgr = cv2.cvtColor(
        result, cv2.COLOR_RGB2BGR
    )

    cv2.imwrite(
        str(OUTPUT / filename),
        output_bgr
    )

    # Record parameters in requested order
    records.append([
        number,
        filename,
        "Combined",
        red,
        green,
        blue,
        tint,
        temp,
        lift,
        gamma,
        gain,
        offset,
        shift,
        reduction
    ])


# --------------------------------------------------
# SAVE EXCEL TO PARENT DIRECTORY
# --------------------------------------------------

df = pd.DataFrame(records, columns=[
    "Nbr",
    "Image",
    "Method",
    "Red_Curve",
    "Green_Curve",
    "Blue_Curve",
    "Tint",
    "Temperature",
    "Lift",
    "Gamma",
    "Gain",
    "Offset",
    "Hue_Shift",
    "Green_Saturation_Reduction"
])

df.to_excel(OUTPUT.parent / "Combined.xlsx", index=False)


# --------------------------------------------------
# RESULTS
# --------------------------------------------------

print(f"Generated {len(records)} images.")
print(f"Output folder: {OUTPUT}")
print(f"Excel file: {OUTPUT.parent / 'Combined-Color-Grading.xlsx'}")
