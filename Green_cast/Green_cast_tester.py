# COMBINES Tint, Temperature, Lift, Gamma, Gain and Offset corrections.
# THIS RESULTS IN 360 COMBOS
import cv2
import numpy as np
import PyOpenColorIO as ocio
from pathlib import Path
from itertools import product
import csv

# --------------------------------------------------
# USER SETTINGS
# --------------------------------------------------

INPUT = Path(r"D:\Videos\Xuxa\Color_Tests_New2\Test_030.png")
OUTPUT = Path(r"D:\Videos\Xuxa\Color_Tests2")

OUTPUT.mkdir(parents=True, exist_ok=True)

# Correction strengths: educated starting guesses.
TINT = [-0.12, -0.06, 0.0, 0.06, 0.12]
TEMP = [-0.08, 0.0, 0.08]
LIFT = [-0.025, 0.0]
GAMMA = [0.90, 1.0, 1.10]
GAIN = [0.95, 1.0]
OFFSET = [-0.015, 0.0]

# --------------------------------------------------
# LOAD FRAME
# --------------------------------------------------

image = cv2.imread(str(INPUT), cv2.IMREAD_COLOR)

if image is None:
    raise FileNotFoundError(INPUT)

# OpenCV BGR -> RGB, normalized float32
original = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
original = original.astype(np.float32) / 255.0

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

    result = np.ascontiguousarray(rgb.copy(), dtype=np.float32)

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
# GENERATE ALL COMBINATIONS
# --------------------------------------------------

parameters = product(
    TINT, TEMP, LIFT, GAMMA, GAIN, OFFSET
)

records = []

for number, (t, temp, lift, gamma, gain, offset) in enumerate(
    parameters, start=1
):

    result = apply_temp_tint(original, temp, t)

    result = grade_ocio(
        result, lift, gamma, gain, offset
    )

    result = np.clip(result, 0.0, 1.0)

    filename = f"Test_{number:03d}.png"

    resize = False
    if resize:
        result = cv2.resize(
        result,
        None,
        fx=2,
        fy=2,
        interpolation=cv2.INTER_CUBIC
        )

    output_bgr = cv2.cvtColor(
        (result * 255).astype(np.uint8),
        cv2.COLOR_RGB2BGR
    )

    cv2.imwrite(
        str(OUTPUT / filename),
        output_bgr
    )

    records.append([
        filename, t, temp, lift, gamma, gain, offset
    ])

# --------------------------------------------------
# SAVE PARAMETER LOG
# --------------------------------------------------

with open(OUTPUT / "parameters.csv", "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "Image", "Tint", "Temperature",
        "Lift", "Gamma", "Gain", "Offset"
    ])

    writer.writerows(records)

print(f"Generated {len(records)} images.")
print(f"Output folder: {OUTPUT}")
