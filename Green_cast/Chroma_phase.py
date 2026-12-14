# THIS WAS THE WINNING METHOD: CHROMA PHASE CHANGE
# ADDS MORE VARIABLES TO THE COMBO
import cv2
import numpy as np
import os
import pandas as pd

# --------------------------------------------------
# PARAMETERS
# --------------------------------------------------

Input_Image = r"D:\Videos\Xuxa\Output_Proteus\frame_0022.png"
Output_Dir = r"D:\Videos\Xuxa\Chroma_Phase3"

Excel_File = os.path.join(os.path.dirname(Output_Dir),"Chroma_Phase2.xlsx")

Chroma_Phases = list(range(-90, 91, 10))

# Chroma_Saturations = [0.8, 1.0, 1.2]

Chroma_Saturations = [ 0.3, 0.5, 0.7, 0.9, 1.1, 1.3]

Chroma_Offsets_I = [-0.05, 0, 0.05]
Chroma_Offsets_Q = [-0.05, 0, 0.05]

os.makedirs(Output_Dir, exist_ok=True)

# --------------------------------------------------
# READ IMAGE
# --------------------------------------------------

Image = cv2.imread(Input_Image)

if Image is None:
    raise FileNotFoundError(Input_Image)

# Convert BGR to RGB, normalized to 0-1
RGB = cv2.cvtColor(Image, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0

# --------------------------------------------------
# RGB TO YIQ
# --------------------------------------------------

Transform = np.array([
    [0.299,  0.587,  0.114],
    [0.596, -0.274, -0.322],
    [0.211, -0.523,  0.312]
], dtype=np.float32)

YIQ = RGB @ Transform.T

Y = YIQ[:, :, 0]
I = YIQ[:, :, 1]
Q = YIQ[:, :, 2]

# --------------------------------------------------
# YIQ TO RGB
# --------------------------------------------------

Inverse_Transform = np.array([
    [1.000,  0.956,  0.621],
    [1.000, -0.272, -0.647],
    [1.000, -1.106,  1.703]
], dtype=np.float32)

# --------------------------------------------------
# EXCEL
# --------------------------------------------------

Excel_Data = []

# --------------------------------------------------
# CHROMA PHASE, SATURATION AND OFFSETS
# --------------------------------------------------

Total = (
    len(Chroma_Phases) *
    len(Chroma_Saturations) *
    len(Chroma_Offsets_I) *
    len(Chroma_Offsets_Q)
)

Counter = 0

for Phase in Chroma_Phases:

    Theta = np.deg2rad(Phase)

    for Chroma_Saturation in Chroma_Saturations:

        I_Scaled = I * Chroma_Saturation
        Q_Scaled = Q * Chroma_Saturation

        # Chroma phase rotation
        I_Rotated = I_Scaled * np.cos(Theta) - Q_Scaled * np.sin(Theta)
        Q_Rotated = I_Scaled * np.sin(Theta) + Q_Scaled * np.cos(Theta)

        for Chroma_Offset_I in Chroma_Offsets_I:

            for Chroma_Offset_Q in Chroma_Offsets_Q:

                Counter += 1

                # Chroma offsets
                I_New = I_Rotated + Chroma_Offset_I
                Q_New = Q_Rotated + Chroma_Offset_Q

                Corrected_YIQ = np.stack(
                    (Y, I_New, Q_New), axis=-1
                )

                # --------------------------------------------------
                # YIQ TO RGB
                # --------------------------------------------------

                Corrected_RGB = Corrected_YIQ @ Inverse_Transform.T

                # Clip RGB values
                Corrected_RGB = np.clip(Corrected_RGB, 0, 1)

                # Convert back to BGR
                Corrected_Image = cv2.cvtColor(
                    (Corrected_RGB * 255).astype(np.uint8),
                    cv2.COLOR_RGB2BGR
                )

                # Save
                Image_Name = f"TEST_{Counter:04d}.PNG"
                Output_File = os.path.join(Output_Dir, Image_Name)

                cv2.imwrite(Output_File, Corrected_Image)

                Excel_Data.append([
                    Counter,
                    Image_Name,
                    Phase,
                    Chroma_Saturation,
                    Chroma_Offset_I,
                    Chroma_Offset_Q
                ])

                print(f"[{Counter}/{Total}] Generated: {Output_File}")

# --------------------------------------------------
# SAVE EXCEL
# --------------------------------------------------

DF = pd.DataFrame(
    Excel_Data,
    columns=[
        "Nbr",
        "Image",
        "Chroma_Phase",
        "Chroma_Saturation",
        "Chroma_Offset_I",
        "Chroma_Offset_Q"
    ]
)
 
if not os.path.exists(Excel_File):
   DF.to_excel(Excel_File, index=False)
   print(f"Excel saved: {Excel_File}")
else:
    print("Excel already created!")

print("Finished.")
