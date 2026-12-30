@echo off
REM THIS CODE WAS CREATED BY JOSE R. SOUSA
REM SEVEN INPUT PARAMETERS NEED TO BE PASSED TO THE CODE AT CALL TIME
REM 6TH PMT (Y) IS ONLY USED TO RENAME FILES IN THE INPUT FOLDER SO THEY ARE LIKE: FRAME_0001-FRAME_N
REM E.G.: call_AI Iris 1 chr-2 15 24 Input "" pause N "" 0.6 1
REM "" IN THE OUTPUT FOLDER SAYS TO CREATE A NEW OUTPUT FOLDER AT THE FIRST RUN
REM TO IGNORE A PMT, USE "" FOR IT

REM PROTEUS: GENERAL ENHANCEMENT FOR MOST VIDEOS. IT HAS THE PMT RDT IF INTERPOLATION

REM IRIS: SPECIAL ENHANCEMENT FOR FACES. REM Iris doesn't have pmt: rdt=%rdt% 

REM NYX: DEDICATED DENOISING

REM ARTEMIS: DENOISE AND SHARPEN

REM THEIA: HIGH FIDELITY AND DETAIL ENHANCEMENT

REM GAIA: Upscale HQ: If your goal is to upscale high-quality footage to HD or 4K resolutions while 
REM preserving details, Gaia is a suitable choice. 

REM PMT 1) THE ENHANCE MODEL (Proteus / Iris / Nyx / Artemis / Theia / Gaia for HQ footage)
REM PMT 2) THE SCALING FACTOR (1, 2, 4). FOR 0, CHANGE MANUALLY.
REM PMT 3) THE INTERPOLATION MODEL (apo-8 / chr-2)
REM PMT 4) THE ORIGINAL FPS
REM PMT 5) THE TARGET FPS
REM PMT 6) THE INPUT FOLDER.
REM PMT 7) THE OUT FOLDER/FLAG
REM PMT 8) PAUSE TO CHECK THE PMT VALUES (Pause).
REM PMT 9) Y TO RENAME FRAMES
REM PMT 10) THE NUMBER OF FRAMES TO PROCESS
REM PMT 11) THE ASSIGNED VRAM
REM PMT 12) SLOW MOTION FACTOR 
REM PMT 13) RECOVER ORIGINAL DETAIL/BLEND 
REM PMT 14) RECOVER ORIGINAL DETAIL/BLEND 

REM IT SEEMS THAT FILTER NEEDS AT LEAST 4 IMAGES TO PROCESS OR IT WON'T DO IT.
setlocal enabledelayedexpansion

REM SET ALL INPUT PARAMETERS (CODE SETS A DEFAULT FOR NO PARAMETER PROVIDED)
REM setlocal

REM #########################################################################
REM READS THE INPUT PMTS

REM Model
set Sel_model=%~1
REM Scaling
set Scale_factor=%~2

REM IM
set Inter_model=%~3
REM ORIGINAL FPS
set Orig_FPS=%~4
REM TARGET FPS
set Target_FPS=%~5
REM Input Folder
set Input_Subdir=%~6
REM Output Folder
set Output_dir=%~7
REM Pause
set Inp_Pause=%~8
REM FRAME Renaming
set Inp_rename=%~9
REM Number of frames to process
shift
set Req_frames=%~9
REM ASSIGNED VRAM
shift
set VRAM=%~9
REM SLOW MOTION
shift
set Slowmo=%~9
REM RECOVER ORIGINAL DETAIL/BLEND
shift
set rec_orig_detail=%~9
REM NOISE
shift
set Noise=%~9
REM DETAILs
shift
set Details=%~9

REM SET THE BASE DIRECTORY HERE AND THE REST IS MOSTLY AUTOMATICALLY SET
set "Base_Dir=%CD%"

REM RECOVER ORIGINAL DETAIL / BLEND 
REM IN MODELS: PROTEUS/IRIS/NYX/ARTEMIS
REM NOT IN: GAIA / THEIA (NOT IN RHEA EITHER, BUT RHEA IS UNUSABLE ANYWAY)
REM Purpose: mixes a fraction of the original unprocessed frame back into the enhanced output.
REM Effect: prevents over-sharpening or "hallucination" by the AI; preserves naturalness and prevents artifacts.
REM Scope: global frame blending, not just micro-texture.
REM Always optional - you choose how much original image you want to "retain."
REM PMT IS CALLED BLEND IN THE FILTER
REM RANGE: 0.0 TO 1.0
REM - 0.3 — stronger AI enhancement, less original detail retained.
REM - 0.4 — good balance; your current setting is reasonable.
REM - 0.5 — more natural, less aggressive enhancement.
REM - 0.6–0.7 — increasingly close to the original, with weaker enhancement.
if "%rec_orig_detail%"=="" (
    set rec_orig_detail=0.4
)

REM 0=no denoise, 0.1 to 1 (higher=remove more noise)
if "%Noise%"=="" (
    set noise=0
)

REM Sharpen/enhance details: 0.1 to 1 (0=no sharpening)
REM Purpose: tells the AI to try to add or enhance fine textures and micro-details in the frame
REM that may have been lost due to compression, blur, or denoising.
REM Effect: makes edges sharper, surfaces more detailed.
REM Scope: mostly local detail, often affects textures in foliage, hair, fabric, etc.
REM Range: 0.0 TO 1.0
REM Default / safe: 0.3 – 0.4
REM Adds visible detail without making textures harsh or unnatural
REM Stronger: 0.5 – 0.6
REM For softer or compressed footage, but can look "crispy" if too high
if "%Details%"=="" (
    set details=0.3
)

REM Optional slight blur before processing (0=no pre-blur)
set preblur=0

REM Recover Detail (rdt)
REM USED IN INTERPOLATION
REM Stands for Replace Duplicate Threshold.
REM It controls how sensitive Topaz is when identifying duplicate or nearly identical frames:
REM -Higher sensitivity: more similar frames may be replaced with interpolated frames.
REM -Lower sensitivity: fewer frames are treated as duplicates.
set rdt=0.1

REM #########################################################################
REM SET THE CHOSEN MODEL

REM ASSUME CODE CAN RUN
set "Run_code=1"

REM Use if/else to assign the corresponding value to Model
set "Valid_model=1"
if /I "%Sel_model%"=="Proteus" (
    REM nothing
) else if /I "%Sel_model%"=="Iris" (
    REM nothing
) else if /I "%Sel_model%"=="Nyx" (
    REM nothing
) else if /I "%Sel_model%"=="Artemis" (
    REM nothing
) else if /I "%Sel_model%"=="Gaia" (
    REM nothing
) else if /I "%Sel_model%"=="Theia" (
    REM nothing
) else (
    echo Invalid model selected.
    set "Valid_model=0"
    set "Run_code=0"
)

REM SET INPUT AND OUTPUT DIRECTORIES
set Input_dir=%Base_Dir%\%Input_subdir%

REM ASSUME THE INPUT DIR EXISTS
set "Dir_Exists=1"
if not exist "%Input_Dir%\" (
   set "Dir_Exists=0"
   set "Run_code=0"
)

if "%Run_code%"=="0" (
    echo Input folder doesn't exist! 
    echo Usage: Call_AI PMT1-PMT15
    echo Example: call_AI Iris 1 chr-2 15 24 Input "" pause N "" 0.6 1 0.4 0 0.3
    echo PMT 1: THE ENHANCE MODEL ^(Proteus / Iris / Nyx / Artemis / Theia / Gaia^)
    echo PMT 2: THE SCALING FACTOR ^(0, 1, 2, 4^): 0-MANUALLY
    echo PMT 3: THE INTERPOLATION MODEL ^(apo-8 / chr-2^):
    echo PMT 4: THE ORIGINAL FPS
    echo PMT 5: THE TARGET FPS
    echo PMT 6: THE INPUT FOLDER.
    echo PMT 7: THE OUTPUT FOLDER ^(LEAVE BLANK^)
    echo PMT 8: PAUSE TO CHECK THE PMT VALUES ^(Pause^):
    echo PMT 9: Y TO RENAME FRAMES
    echo PMT 10: THE NUMBER OF FRAMES TO PROCESS
    echo PMT 11: THE VRAM
    echo PMT 12: SLOW MOTION FACTOR
    echo PMT 13: RECOVER ORIGINAL DETAIL/BLEND ^(Default=0.4^)
    echo PMT 14: NOISE ^(Default=0^)
    echo PMT 15: DETAILS ^(SHARPRNING AND AI-ADDED DETAILS^) ^(Default=0.3^)
    exit /b 1
)

REM #########################################################################
REM START OF THE LOGIC

REM THE DEFAULT MODEL
if "%Sel_model%"=="" (
    set "Sel_model=Proteus"
)

REM VRAM USE AS A PERC OF GPU VRAM
if "%VRAM%"=="" (
    set VRAM=0.6
)

REM SLOWMO FACTOR
if "%Slowmo%"=="" (
    set Slowmo=1
)

REM estimate controls motion/temporal analysis depth
REM It's very expensive computationally
REM VALUES=1 (fastest) To 8 (slowest) (Default=0)
set estimate=0

REM INSTANCES (DEFAULT IS 1)
set instances=1

REM SCALING PARAMETER (MAY BE RESET AUTOMATICALLY)
REM scale=0:w=960:h=720 → Estimates AI scaling factor to reach the required dimensions.
REM scale=1 → forces 1× processing (no AI upscaling).
REM scale=2 → forces 2× AI upscaling.
REM scale=4 → forces 4× AI upscaling.
REM IF SCALE PMT IS NOT PASSED, ASSUMES 1 (NO UPSCALING)
if "%Scale_factor%"=="" (
    set "Scale_factor=1"
)


REM DON'T FORGET TO SET THE INPUT/OUTPUT IMAGE TYPE
set Ext=png

REM COUNT FRAMES
set "total_inp_frames=0"

for /f "delims=" %%F in ('dir /b /a-d /on "%input_dir%\frame_*.%Ext%" 2^>nul') do (
    set /a total_inp_frames+=1
)

echo Total input frames: %total_inp_frames%

REM Get first and last input frame filenames
set "first_inp_frame="
set "last_inp_frame="

for /f "delims=" %%F in ('dir /b /a-d /on "%input_dir%\frame_*.%Ext%" 2^>nul') do (
    if not defined first_inp_frame set "first_inp_frame=%%~nF"
    set "last_inp_frame=%%~nF"
)

echo First frame: %first_inp_frame%
echo Last frame:  %last_inp_frame%

set "first_frame_num=%first_inp_frame:frame_=%"
set "last_frame_num=%last_inp_frame:frame_=%"
REM CONVERTS TO DECIMAL
set /a first_frame_num=1%first_frame_num%-10000
set /a last_frame_num=1%last_frame_num%-10000
REM GETS THE DIFFERENCE BT FIRST AND LAST FRAME
set /a frame_diff=last_frame_num-first_frame_num+1

echo First frame: %first_frame_num%
echo Last frame:  %last_frame_num%
echo Different bt the first and last frames: %frame_diff%
echo Total frames: %total_inp_frames%