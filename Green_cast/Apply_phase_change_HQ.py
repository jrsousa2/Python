import cv2
import numpy as np
import os
from pathlib import Path

# FOLDERS
Input_Dir = r"D:\Videos\Xuxa_cut_P1\Input"
Output_Dir = r"D:\Videos\Xuxa_cut_P1\HQ-out"

# PARAMETERS: [Chroma_Phase, Chroma_Saturation, Chroma_Offset_I, Chroma_Offset_Q]
Chroma_Params = [50, 1.1, 0, 0.05]

# RGB TO YIQ
RGB_to_YIQ = np.array([
    [0.299,  0.587,  0.114],
    [0.596, -0.274, -0.322],
    [0.211, -0.523,  0.312]
], dtype=np.float32)

# YIQ TO RGB
YIQ_to_RGB = np.array([
    [1.000,  0.956,  0.621],
    [1.000, -0.272, -0.647],
    [1.000, -1.106,  1.703]
], dtype=np.float32)


def Process_Images():

    Chroma_Phase, Chroma_Saturation, Chroma_Offset_I, Chroma_Offset_Q = Chroma_Params

    os.makedirs(Output_Dir, exist_ok=True)

    Extensions = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"}

    Files = [
        f for f in Path(Input_Dir).iterdir()
        if f.is_file() and f.suffix.lower() in Extensions
    ]

    if not Files:
        print("No images found.")
        return

    for Input_File in Files:

        # READ WITHOUT FORCING 8-BIT
        Image = cv2.imread(str(Input_File), cv2.IMREAD_UNCHANGED)

        if Image is None:
            print(f"Could not read: {Input_File.name}")
            continue

        # DETERMINE BIT DEPTH
        if Image.dtype == np.uint8:
            Max_Value = 255.0
        elif Image.dtype == np.uint16:
            Max_Value = 65535.0
        else:
            print(f"Unsupported image depth: {Input_File.name}")
            continue

        # SEPARATE ALPHA, IF PRESENT
        Alpha = None

        if Image.ndim == 3 and Image.shape[2] == 4:
            Alpha = Image[:, :, 3]
            Image = Image[:, :, :3]

        # CONVERT BGR TO RGB AND NORMALIZE
        RGB = cv2.cvtColor(Image, cv2.COLOR_BGR2RGB)
        RGB = RGB.astype(np.float32) / Max_Value

        # RGB TO YIQ
        YIQ = RGB @ RGB_to_YIQ.T

        Y = YIQ[:, :, 0]
        I = YIQ[:, :, 1]
        Q = YIQ[:, :, 2]

        # CHROMA SATURATION
        I *= Chroma_Saturation
        Q *= Chroma_Saturation

        # CHROMA PHASE ROTATION
        Angle = np.deg2rad(Chroma_Phase)

        I_Rotated = I * np.cos(Angle) - Q * np.sin(Angle)
        Q_Rotated = I * np.sin(Angle) + Q * np.cos(Angle)

        # CHROMA OFFSETS
        I_Rotated += Chroma_Offset_I
        Q_Rotated += Chroma_Offset_Q

        # REBUILD YIQ
        YIQ_Corrected = np.stack(
            (Y, I_Rotated, Q_Rotated), axis=2
        )

        # YIQ TO RGB
        RGB_Corrected = YIQ_Corrected @ YIQ_to_RGB.T

        # CLIP TO VALID RGB RANGE
        RGB_Corrected = np.clip(RGB_Corrected, 0.0, 1.0)

        # CONVERT BACK USING ROUNDING, NOT TRUNCATION
        RGB_Output = np.rint(RGB_Corrected * Max_Value).astype(Image.dtype)

        # RGB TO BGR
        BGR_Output = cv2.cvtColor(RGB_Output, cv2.COLOR_RGB2BGR)

        # RESTORE ALPHA, IF PRESENT
        if Alpha is not None:
            BGR_Output = np.dstack((BGR_Output, Alpha))

        # SAVE WITH ORIGINAL EXTENSION AND BIT DEPTH
        Output_File = os.path.join(Output_Dir, Input_File.name)

        Success = cv2.imwrite(Output_File, BGR_Output)

        if Success:
            print(f"Saved: {Input_File.name}")
        else:
            print(f"Could not save: {Input_File.name}")

    print(f"\nFinished. Processed {len(Files)} files.")


Process_Images()