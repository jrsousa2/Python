
# THIS CODE RECEIVES AN INPUT FOLDER
# IT APPLIES 6 DIFFERENT CHROMA CORRECTIONS TO ALL THE IMGS
# AND SAVES EACH RESULT TO A DIFFERENT OUTPUT FOLDER

import cv2
import numpy as np
import os

# --------------------------------------------------
# PARAMETERS
# --------------------------------------------------

Input_Dir = r"D:\Videos\Xuxa\Estrela"
Output_Dir = r"D:\Videos\Xuxa\Chroma_upg"

# [Chroma_Phase, Chroma_Saturation, Chroma_Offset_I, Chroma_Offset_Q]

Chroma_Params = [
    [10, 0.7, 0, 0.05],
    [50, 1.1, 0, 0.05],
    [80, 1.1, 0.05, 0.05],
    [80, 1.3, 0.05, 0.05],
    [90, 0.9, 0.05, 0.05],
    [90, 1.3, 0.05, -0.05],
    [90, 1.3, 0.05, 0],
    [90, 1.3, 0.05, 0.05]
]

# --------------------------------------------------
# MAIN ROUTINE
# --------------------------------------------------

def Process_Images():

    # --------------------------------------------------
    # RGB TO YIQ
    # --------------------------------------------------

    Transform = np.array([
        [0.299,  0.587,  0.114],
        [0.596, -0.274, -0.322],
        [0.211, -0.523,  0.312]
    ], dtype=np.float32)

    # --------------------------------------------------
    # YIQ TO RGB
    # --------------------------------------------------

    Inverse_Transform = np.array([
        [1.000,  0.956,  0.621],
        [1.000, -0.272, -0.647],
        [1.000, -1.106,  1.703]
    ], dtype=np.float32)

    # --------------------------------------------------
    # INPUT IMAGES
    # --------------------------------------------------

    Image_Extensions = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")

    Images = [
        File for File in os.listdir(Input_Dir)
        if File.lower().endswith(Image_Extensions)
    ]

    Total = len(Images)

    # --------------------------------------------------
    # PROCESS EACH PARAMETER SET
    # --------------------------------------------------

    for Param_Counter, Chroma_Params_Set in enumerate(Chroma_Params, start=1):

        Output_Folder = Output_Dir + str(Param_Counter)

        os.makedirs(Output_Folder, exist_ok=True)

        # --------------------------------------------------
        # INPUT PARAMETERS
        # --------------------------------------------------

        Chroma_Phase = Chroma_Params_Set[0]
        Chroma_Saturation = Chroma_Params_Set[1]
        Chroma_Offset_I = Chroma_Params_Set[2]
        Chroma_Offset_Q = Chroma_Params_Set[3]

        Theta = np.deg2rad(Chroma_Phase)

        print(f"\nProcessing parameter set {Param_Counter}/{len(Chroma_Params)}")
        print(f"Chroma Params: {Chroma_Params_Set}")
        print(f"Output Folder: {Output_Folder}")

        # --------------------------------------------------
        # PROCESS IMAGES
        # --------------------------------------------------

        for Counter, Image_Name in enumerate(Images, start=1):

            Input_File = os.path.join(Input_Dir, Image_Name)

            Image = cv2.imread(Input_File)

            if Image is None:
                print(f"[{Counter}/{Total}] Skipped: {Image_Name}")
                continue

            # --------------------------------------------------
            # READ IMAGE
            # --------------------------------------------------

            RGB = cv2.cvtColor(
                Image, cv2.COLOR_BGR2RGB
            ).astype(np.float32) / 255.0

            # --------------------------------------------------
            # RGB TO YIQ
            # --------------------------------------------------

            YIQ = RGB @ Transform.T

            Y = YIQ[:, :, 0]
            I = YIQ[:, :, 1]
            Q = YIQ[:, :, 2]

            # --------------------------------------------------
            # CHROMA SATURATION
            # --------------------------------------------------

            I_Scaled = I * Chroma_Saturation
            Q_Scaled = Q * Chroma_Saturation

            # --------------------------------------------------
            # CHROMA PHASE ROTATION
            # --------------------------------------------------

            I_Rotated = I_Scaled * np.cos(Theta) - Q_Scaled * np.sin(Theta)
            Q_Rotated = I_Scaled * np.sin(Theta) + Q_Scaled * np.cos(Theta)

            # --------------------------------------------------
            # CHROMA OFFSETS
            # --------------------------------------------------

            I_New = I_Rotated + Chroma_Offset_I
            Q_New = Q_Rotated + Chroma_Offset_Q

            Corrected_YIQ = np.stack(
                (Y, I_New, Q_New), axis=-1
            )

            # --------------------------------------------------
            # YIQ TO RGB
            # --------------------------------------------------

            Corrected_RGB = Corrected_YIQ @ Inverse_Transform.T

            Corrected_RGB = np.clip(Corrected_RGB, 0, 1)

            Corrected_Image = cv2.cvtColor(
                (Corrected_RGB * 255).astype(np.uint8),
                cv2.COLOR_RGB2BGR
            )

            # --------------------------------------------------
            # SAVE
            # --------------------------------------------------

            Output_File = os.path.join(Output_Folder, Image_Name)

            cv2.imwrite(Output_File, Corrected_Image)

            print(f"[{Counter}/{Total}] Generated: {Output_File}")

    print("\nFinished.")


# --------------------------------------------------
# RUN
# --------------------------------------------------

Process_Images()
