# HUE-SATURATION-RGB
# Hue vs Hue	5	Green hue only
# Hue vs Saturation	4	Green saturation only
# RGB Curves	27	Red, green and blue curves

import cv2
import numpy as np
from pathlib import Path
from itertools import product
# import csv
import pandas as pd

# --------------------------------------------------
# USER SETTINGS
# --------------------------------------------------

INPUT = Path(r"D:\Videos\Xuxa\Input-rand\frame_0016.png")
OUTPUT = Path(r"D:\Videos\Xuxa\Hue-Sat-RGB-3")

OUTPUT.mkdir(parents=True, exist_ok=True)

# Hue vs Hue
HUE_SHIFT = [-8, -4, 0, 4, 8]

# Hue vs Saturation
GREEN_SAT = [0.0, 0.15, 0.30, 0.45]

# RGB Curves
RED_CURVE = [-0.08, 0.0, 0.08]
GREEN_CURVE = [-0.08, 0.0, 0.08]
BLUE_CURVE = [-0.08, 0.0, 0.08]

# Green selection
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
# SAVE OUTPUT
# --------------------------------------------------

records = []
number = 0


def save_test(result, method, parameters, upscale=False):

    global number

    number += 1

    filename = f"Test_{number:03d}.png"

    # UPSCALE
    if upscale:
        result = cv2.resize(
            result,
            None,
            fx=2,
            fy=2,
            interpolation=cv2.INTER_CUBIC
        )

    output_bgr = cv2.cvtColor(
        result, cv2.COLOR_RGB2BGR
    )

    cv2.imwrite(
        str(OUTPUT / filename),
        output_bgr
    )

    # records.append([
    #     filename, method, *parameters
    # ])

    if method == "Hue_vs_Hue":
        records.append([number, filename, method, parameters[0], None, None, None, None])

    elif method == "Hue_vs_Saturation":
        records.append([number, filename, method, None, parameters[0], None, None, None])

    elif method == "RGB_Curves":
        records.append([number, filename, method, None, None, *parameters])


# --------------------------------------------------
# 1. HUE VS HUE: 5 IMAGES
# --------------------------------------------------

for shift in HUE_SHIFT:

    result = apply_hue_vs_hue(
        original, shift
    )

    save_test(
        result, "Hue_vs_Hue", [shift]
    )


# --------------------------------------------------
# 2. HUE VS SATURATION: 4 IMAGES
# --------------------------------------------------

for reduction in GREEN_SAT:

    result = apply_hue_vs_saturation(
        original, reduction
    )

    save_test(
        result,
        "Hue_vs_Saturation",
        [reduction]
    )


# --------------------------------------------------
# 3. RGB CURVES: 27 IMAGES
# --------------------------------------------------

for red, green, blue in product(
    RED_CURVE,
    GREEN_CURVE,
    BLUE_CURVE
):

    result = apply_rgb_curves(
        original, red, green, blue
    )

    save_test(
        result,
        "RGB_Curves",
        [red, green, blue]
    )

# --------------------------------------------------
# SAVE EXCEL
# --------------------------------------------------

df = pd.DataFrame(records, columns=[
    "Image",
    "Method",
    "Hue_Shift",
    "Green_Saturation_Reduction",
    "Red_Curve",
    "Green_Curve",
    "Blue_Curve"
])

df.to_excel(OUTPUT.parent / "Hue-Sat-RGB-New.xlsx", index=False)

print(f"Generated {len(records)} images.")
print(f"Output folder: {OUTPUT}")
