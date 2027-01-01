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
REM PMT 9) THE NUMBER OF FRAMES TO PROCESS
REM PMT 10) THE ASSIGNED VRAM
REM PMT 11) SLOW MOTION FACTOR 
REM PMT 12) RECOVER ORIGINAL DETAIL/BLEND 
REM PMT 13) RECOVER ORIGINAL DETAIL/BLEND 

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
REM Number of frames to process
set Req_frames=%~9
REM ASSIGNED VRAM
shift
set VRAM=%~9
REM SLOW MOTION
shift
set Slowmo=%~9
REM RECOVER ORIGINAL DETAIL/BLEND
shift
set Rec_orig_detail=%~9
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
if "%Rec_orig_detail%"=="" (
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
set Rdt=0.1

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
    echo Example: call_AI Iris 1 chr-2 15 24 Input "" pause "" 0.6 1 0.4 0 0.3
    echo PMT 1: THE ENHANCE MODEL ^(Proteus / Iris / Nyx / Artemis / Theia / Gaia^)
    echo PMT 2: THE SCALING FACTOR ^(0, 1, 2, 4^): 0-MANUALLY
    echo PMT 3: THE INTERPOLATION MODEL ^(apo-8 / chr-2^):
    echo PMT 4: THE ORIGINAL FPS
    echo PMT 5: THE TARGET FPS
    echo PMT 6: THE INPUT FOLDER.
    echo PMT 7: THE OUTPUT FOLDER ^(LEAVE BLANK^)
    echo PMT 8: PAUSE TO CHECK THE PMT VALUES ^(Pause^):
    echo PMT 9: THE NUMBER OF FRAMES TO PROCESS
    echo PMT 10: THE VRAM
    echo PMT 11: SLOW MOTION FACTOR
    echo PMT 12: RECOVER ORIGINAL DETAIL/BLEND ^(Default=0.4^)
    echo PMT 13: NOISE ^(Default=0^)
    echo PMT 14: DETAILS ^(SHARPENING AND AI-ADDED DETAILS^) ^(Default=0.3^)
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

REM DON'T FORGET TO SET THE INPUT/OUTPUT IMAGE TYPE
set Ext=png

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

REM LOGIC TO CHECK IF THE FRAMES ARE IN ORDER
REM THAT IS DONE BY SUBTRACTING THE NUMBER OF THE LAST FROM THE FIRST
REM IF IT MATCHES THE COUNT IT'S IN THE RIGHT ORDER
set Inp_rename=N
if "%output_dir%"=="" (
    REM COUNT FRAMES
    set "total_inp_frames=0"

    for /f "delims=" %%F in ('dir /b /a-d /on "%input_dir%\frame_*.%Ext%" 2^>nul') do (
        set /a total_inp_frames+=1
    )

    REM Get first and last input frame filenames
    set "first_inp_frame="
    set "last_inp_frame="

    for /f "delims=" %%F in ('dir /b /a-d /on "%input_dir%\frame_*.%Ext%" 2^>nul') do (
        if not defined first_inp_frame set "first_inp_frame=%%~nF"
        set "last_inp_frame=%%~nF"
    )

    set "first_frame_num=!first_inp_frame:frame_=!"
    set "last_frame_num=!last_inp_frame:frame_=!"

    REM CONVERTS TO DECIMAL
    set /a first_frame_num=1!first_frame_num!-10000
    set /a last_frame_num=1!last_frame_num!-10000

    REM GETS THE DIFFERENCE BT FIRST AND LAST FRAME
    set /a frame_diff=last_frame_num-first_frame_num+1

    echo Total input frames: !total_inp_frames! ^(First: !first_inp_frame! -- Last: !last_inp_frame!^)
    echo.

    REM CHECK IF DIFFERENT
    if !first_frame_num! neq 1 (
        set Inp_rename=Y
    )    

    if !last_frame_num! neq !total_inp_frames! (
        set Inp_rename=Y
    )    
)

REM RENAMES THE FILES IN THE SEQUENCE 1 TO N IF 6TH PMT=Y
if /I "%Inp_rename%"=="Y" (
    echo Renaming frames in %Input_dir%
    set "Folder=%Input_dir%"
    set /a n=0

    for /f "delims=" %%F in ('dir /b /a-d /on "!Folder!\*.%Ext%"') do (
        set /a n+=1
        set "num=0000!n!"
        set "num=!num:~-4!"
        ren "!Folder!\%%F" "temp_!num!.%Ext%"
    )

    for /f "delims=" %%F in ('dir /b /a-d /on "!Folder!\temp_*.%Ext%"') do (
        set "name=%%~nF"
        ren "!Folder!\%%F" "frame_!name:~5!.%Ext%"
    )
)

REM THE OUTPUT FOLDER IS NAMED AFTER THE CHOSEN MODEL
REM AT THE FIRST CALL, "" INDICATES TO CREATE A NEW OUTPUT FOLDER
if "%Run_code%"=="1" (
    if "%output_dir%"=="" (
        set "output_dir=%Base_Dir%\Output_%Sel_model%"

        if exist "%output_dir%\" (
            echo.
            echo Folder already exists, creating new one!
            call :NewOutputDir
        ) else (
            echo.
            echo Folder doesn't exist, creating it...
            mkdir "!output_dir!"
        )
    ) else (
        echo Not the first call, using the existing output folder!
    )
)

REM endlocal

REM #########################################################################
REM #########################################################################
REM SET THE VARIABLES

if "%Scale_factor%"=="1" (
    set "Upscale="
) else if "%Scale_factor%"=="2" (
    set "Upscale="
) else if "%Scale_factor%"=="4" (
    if /I "%Sel_model%"=="Nyx" (
        set "Upscale=%Scale_factor%"
    ) else (
        set "Upscale="
    )
) else (
    set "Upscale=%Scale_factor%"
)

REM FIX FOR NYX MAX UPSCALING
if /I "%Sel_model%"=="Nyx" (
    if "%Scale_factor%"=="4" (
        set Scale_factor=2
    )
)

REM RE-SCALING VIDEO (IF IT'S SET TO NO, DIMENSIONS ARE NOT USED)
if "%Scale_factor%"=="1" (
        set Re_scale_YN=N
    ) else (
        set Re_scale_YN=Y 
)

REM SET THE DIMENSIONS OF THE UPSCALE
REM EXAMPLE: HD=1280X760 / FULL HD=1920X1080
REM NO NEED TO SPECIFY IF NOT RE-SCALING OR RE-SCALING AUTOMATICALLY
if "%Upscale%" neq "" (
    set "Input_file=%Input_dir%\frame_0001.png"

    for /f "tokens=1,2 delims=x" %%A in ('ffprobe -v error -select_streams v:0 -show_entries "stream=width,height" -of "csv=s=x:p=0" "%Input_file%"') do (
        set "dim_Wid=%%A"
        set "dim_Hei=%%B"
    )

    REM OBTAINS THE UPSCALED DIMENSIONS
    set /a Upsc_Wid=!Upscale!*!dim_Wid!
    set /a Upsc_Hei=!Upscale!*!dim_Hei!

    echo Frame Width: !dim_Wid! ^(Upscaled=!Upsc_Wid!^)
    echo Frame Height: !dim_Hei! ^(Upscaled=!Upsc_Hei!^)
)

REM IF RE-SCALING THE VIDEO, IT'S EITHER PADDING WITH VERTICAL BARS OR CROPPING VIDEO BASELINES
set Re_scale_Pad=N

REM IF APPLICABLE, WILL THE ASPECT RATIO FOR THE UPSCALED MATCH THE THE ORIGINAL VIDEO?
set Aspect_ratio_change=N

REM INPUT QUALITY (ONLY USED FOR IRIS)
if /I "%inter_model%"=="apo-8" (
   set Input_quality=low
) else (
   set Input_quality=high
)

REM #########################################################################
REM #########################################################################
REM NO PMTS BELOW

REM MOVES TO C:
C:
REM CHANGES TO TOPAZ FOLDER
cd "C:\Program Files\Topaz Labs LLC\Topaz Video AI"

REM SET SYSTEM VARS JUST IN CASE
set FPS_BROWSER_APP_PROFILE_STRING=Internet Explorer
set FPS_BROWSER_USER_PROFILE_STRING=Default
set SESSIONNAME=Console


REM #########################################################################

REM BLOCK OF NESTED IF'S
if "%Scale_factor%" neq "1" (

    if /I %Aspect_ratio_change%==Y (
        
        REM IF ASPECT RATIO WILL CHANGE SET VAR CROP
        if /I %Re_scale_Pad%==Y (
            REM ADICIONA BARRAS LATERAIS PRA COMPLETAR AS DIMENSOES
            echo.
            echo Padding with vertical bars to obtain desired aspect ratio
            set crop=decrease^,pad=%dim_Wid%:%dim_Hei%:-1:-1:color=black
        ) else (
            REM REDIMENSIONA TIRANDO PARTES DOS LADOS PRA DAR 16:9
            echo.
            echo Cropping frames to obtain desired aspect ratio
            set crop=increase^,crop=%dim_Wid%:%dim_Hei%
        )

        REM FORCE ASPECT RATIO ONLY NEEDED IF ASPECT RATIO IS DIFFERENT FROM ORIGINAL
        set Aspect_ratio=^:force_original_aspect_ratio=%crop%

    ) else (
        REM IF THE ASPECT RATIO IS THE SAME FOR THE UPSCALED AS THE ORIGINAL VIDEO THEN VARIABLE IS BLANK
        echo.
        echo Video aspect ratio won't change
        set Aspect_ratio=
    )

    REM IF NOT RE-SCALING THEN RE_SCALE VAR IS BLANK
    if "%Scale_factor%"=="1" (
        set Re_scale=
    ) else if "%Scale_factor%"=="2" (
        set Re_scale=
    ) else if "%Scale_factor%"=="4" (
        set Re_scale=
    ) else (
        REM SET RE-SCALING VARIABLE
        set Re_scale=^,scale=w=%Upsc_Wid%:h=%Upsc_Hei%:flags=lanczos:threads=0%Aspect_ratio%
    )

) else (
    REM IF NOT RE-SCALING THEN VARIABLE IS BLANK
    set Re_scale=
)

REM NEEDED SO AI UPSCALES THE FRAME
REM THE 2nd UPSCALE IS DONE BY FFMPEG (JUST A TOUCH-UP/ADJUSTMENT)
if "%Scale_factor%" neq "1" (
    if "%Upscale%" neq "" (
        REM set Scale_pmt=:scale=0:w=%Scale_factor%*iw:h=%Scale_factor%*ih
        set Scale_pmt=:scale=0:w=%Upsc_Wid%:h=%Upsc_Hei%
    ) else (
        set Scale_pmt=:scale=%Scale_factor%
    )
) else (
    set Scale_pmt=
)

REM ##################################################################################
REM ##################################################################################

REM DEFINE THE 6 MODELS
REM IMO, THE HIGH QUALITY MODEL IS 3 ACTUALLY, NOT 2


REM Use if/else to assign the corresponding value to Model
if /I "%Sel_model%"=="Proteus" (
    set tvai_model=prob-4
) else if /I "%Sel_model%"=="Iris" (
    if /I "%Input_quality%"=="low" (
        set tvai_model=iris-2
        ) else (
        set tvai_model=iris-3
        )
    set Model=%Iris%
) else if /I "%Sel_model%"=="Nyx" (
    set tvai_model=nyx-3
) else if /I "%Sel_model%"=="Artemis" (
    set tvai_model=ahq-12
) else if /I "%Sel_model%"=="Theia" (
    set tvai_model=thf-4
) else if /I "%Sel_model%"=="Gaia" (
    set tvai_model=ghq-5    
) else (
    echo Invalid model selected!
    pause
)

REM CHECK IF INTERPOLATION MODEL IS CORRECT
if /I "%Inter_model%"=="chr-2" (
    set "Inter_model_match=1"
) else if /I "%Inter_model%"=="apo-8" (
    set "Inter_model_match=1"
) else (
    set "Inter_model_match=0"
) 

REM INTERPOLATION
if "%Inter_model_match%"=="1" (
 set "Inter_model_res=tvai_fi=model=%Inter_model%:slowmo=%Slowmo%:rdt=%rdt%:fps=%target_FPS%:device=0:vram=%vram%:instances=%instances%,"
) else (
 set "Inter_model_res="
)

REM PROTEUS: GENERAL ENHANCEMENT FOR MOST VIDEOS 
REM IRIS: SPECIAL ENHANCEMENT FOR FACES 
REM NYX: DEDICATED DENOISING (SEEMS TO NOT HAVE BLEND PMT)
REM ARTEMIS: DENOISE AND SHARPEN (SEEMS TO NOT HAVE NOISE AND DETAILS)
REM THEIA: HIGH FIDELITY AND DETAIL ENHANCEMENT
REM GAIA: Upscale HQ: If your goal is to upscale high-quality footage to HD or 4K resolutions while 
REM preserving details, Gaia is a suitable choice. 

set Model="%Inter_model_res%tvai_up=model=%tvai_model%%Scale_pmt%:preblur=0:noise=%noise%:details=%details%:halo=0:blur=0:compression=0:estimate=%estimate%:blend=%rec_orig_detail%:device=0:vram=%vram%:instances=%instances%%Re_scale%"

REM #########################################################################
REM DISPLAYS INPUT/OUTPUT

echo.
echo PMT 1: Model=%Sel_Model%
echo PMT 2: Scale factor=%Scale_factor% ^(Upscale=%Upscale%^)
echo PMT 3: Interpolation=%Inter_model% ^(Detail=%rdt%^)
echo PMT 4: Orig FPS=%orig_FPS%
echo PMT 5: Target FPS=%target_FPS%
echo PMT 6: Input Subfolder=%Input_subdir% ^(Parent:%Input_dir%^)
echo PMT 7: Output Folder=%output_dir%
echo PMT 8: Pause=%Inp_pause%
echo PMT 9: Process=%Req_frames%
echo PMT 10: VRAM=%VRAM%
echo PMT 11: Slow motion=%Slowmo%
echo PMT 12: Recover orig detail=%rec_orig_detail%
echo PMT 13: Noise ^(Increasing levels of noise reduction^)=%Noise%
echo PMT 14: Details ^(Extra sharpening^)=%Details%

echo.
echo Aspect_ratio_change=%Aspect_ratio_change% Re_scale_YN=%Re_scale_YN% Re_scale_Padding=%Re_scale_Pad%
echo.

REM Display the result
echo FFMPEG TVAI: %Model%
echo.

echo INPUT/OUTPUT IMG TYPE: %Ext%
echo.

REM Display the IRIS input quality
if /I "%Sel_model%"=="Iris" (
   echo IRIS Input quality is: %Input_quality%
   echo.
)

echo Estimate ^(Lower-^>faster^)=%estimate%
echo GPU VRAM percentage=%vram%
echo Running instances=%instances%
echo.

REM #########################################################################

REM Count image files in the Input directory
for /f %%A in ('dir /b /a-d "%input_dir%\*.%Ext%" 2^>nul ^| find /c /v ""') do set total_inp_frames=%%A

REM Count image files in the output directory
for /f %%A in ('dir /b /a-d "%output_dir%\*.%Ext%" 2^>nul ^| find /c /v ""') do set frames_done=%%A

REM THE NBR OF THE NEXT OUTPUT FRAME
REM IT'S EQUAL REGARDLESS OF THE RATIO
set /a next_out_frame_to_do=frames_done+1

REM THE RATIO BETWEEN TARGET AND ORIGINAL FPS
if "%Inter_model%" neq "" (
    REM INTERPOLATION RATIO
    for /f %%R in ('powershell -NoProfile -Command "%target_FPS% / %orig_FPS%"') do set "ratio=%%R"

    REM TOTAL FRAMES    
    for /f %%R in ('powershell -NoProfile -Command "[math]::Round(%total_inp_frames% * !ratio!)"') do set "total_frames_to_do=%%R"

    REM NEXT INPUT FRAME TO DO
    for /f %%R in ('powershell -NoProfile -Command "[math]::Round(1 + %frames_done% / !ratio!)"') do set "next_inp_frame_to_do=%%R"
) else (
    set ratio=1
    set "total_frames_to_do=%total_inp_frames%"
    set next_inp_frame_to_do=%next_out_frame_to_do%
)    

REM SET START FRAME MANUALLY
REM set next_inp_frame_to_do=30

REM TURN OFF DISPLAY OF CMDS
REM @echo on

REM MAX_FRAMES IS THE REQUIRED NUMBER OF FRAMES IF PROVIDED
REM IT'S ALWAYS LESS OR EQUAL TO THE TOTAL FRAMES
if "%Req_frames%" neq "" (
   if "%Req_frames%" lss %total_frames_to_do% (
        set Max_frames=%Req_frames%
    ) else (
            set Max_frames=%total_frames_to_do%
    )
) else (
    set Max_frames=%total_frames_to_do%
)    

REM CALCULATE HOW MANY FRAMES STILL NEED TO BE PROCESSED
set /a Frames_left_to_do=Max_frames-frames_done

REM DISPLAY INFO BEFORE PROCEEDING
echo Interpolation Ratio: %Ratio%
echo Found %total_inp_frames% (^%Ext%^) files in the input folder
echo Found %frames_done% (^%Ext%^) files in the output folder ^(Out of %total_frames_to_do% to do^)
echo Processing %Max_frames% frames ^(Required: %Req_frames%^)
echo Frames left to do: %Frames_left_to_do%
echo Next input frame to do: %next_inp_frame_to_do% ^(Next output: %next_out_frame_to_do%^)
echo.

REM IF JUST A TEST, MAX_FRAMES IS THE INPUT PMT
if "%Req_frames%" neq "" (
    set "Frames_to_process_cmd=-frames:v %Frames_left_to_do%"
) else (
    set "Frames_to_process_cmd="
)

REM THE CODE AS WILL BE RUN WITH TVAI FILTER
echo BELOW IS THE CMD THAT WILL BE RUN
echo ffmpeg -hide_banner -hwaccel_device 0 -framerate "%orig_FPS%" -start_number %next_inp_frame_to_do% -i "%input_dir%\frame_%%04d.%Ext%" %Frames_to_process_cmd% "-sws_flags" "spline+accurate_rnd+full_chroma_int" "-filter_complex" %Model% "-c:v" "%Ext%" "-pix_fmt" "rgb24" -start_number %next_out_frame_to_do% "%output_dir%\frame_%%04d.%Ext%"
echo.

REM CHECK IF THE VARIABLES ARE RIGHT
if "%Frames_left_to_do%" neq "0" (
   if /I "%inp_pause%"=="pause" (
          pause
   ) 
)

REM IF NOT TO RUN CODE
REM FORCE VALUES THAT WILL NOT MEET CRITERIA
if %Run_code%=="0" (
    set Max_frames=0
    set next_out_frame_to_do=1
)

REM CHECK IF THE CODE NEEDS TO RUN
if %next_out_frame_to_do% lss %Max_frames% (

    REM RUN THE MAIN COMMAND
    ffmpeg -hide_banner -hwaccel_device 0 -framerate "%orig_FPS%" -start_number %next_inp_frame_to_do% -i "%input_dir%\frame_%%04d.%Ext%" %Frames_to_process_cmd% "-sws_flags" "spline+accurate_rnd+full_chroma_int" "-filter_complex" %Model% "-c:v" "%Ext%" "-pix_fmt" "rgb24" -start_number  %next_out_frame_to_do% "%output_dir%\frame_%%04d.%Ext%"
    
    REM IN THE FUTURE, GENERALIZE THE APPROACH TO A NON-CONTINUOUS SEQ OF FRAMES
    REM ffmpeg -hide_banner -hwaccel_device 0 -start_number %next_inp_frame_to_do% -i "%input_dir%\frame_%%04d.%Ext%"  "-sws_flags" "spline+accurate_rnd+full_chroma_int" "-filter_complex" %Model% "-c:v" "%Ext%" "-pix_fmt" "rgb24" -start_number  %next_inp_frame_to_do% -y "%output_dir%\frame_%%04d.%Ext%"
    REM -pattern_type glob -i "D:\Videos\Xuxa\input-random-2\frame_*.png"
    
    REM GOES BACK TO ORIGINAL DRIVE:
    D:

    REM END OF SCRIPT
    echo.
    echo.
    echo FINISHED CURRENT BATCH

    REM HERE THE BATCH SCRIPT IS CALLED AGAIN.
    echo RESTARTING...
    REM echo "%Sel_Model%" "%Scale_factor%" "%Input_subdir%" "%Output_dir%" "pause" "N"

    rem call_AI AGAIN WITH THE SAME INPUT PMTS AS BEFORE
    @REM  set PMT_1="%Sel_Model%" "%Scale_factor%" "%Inter_model%" "%orig_FPS%" "%target_FPS%" "%Input_subdir%" "%Output_dir%"
    @REM  set PMT_2="%inp_pause%" "N" "%Req_frames%" "%VRAM%" "%SLOWMO%" "%rec_orig_detail%" "%Noise%" "%DETAIL%"
    @REM  call "call_AI" %PMT_1% %PMT_2%
    call "call_AI" "%Sel_Model%" "%Scale_factor%" "%Inter_model%" "%orig_FPS%" "%target_FPS%" "%Input_subdir%" "%Output_dir%" "%inp_pause%" "%Req_frames%" "%VRAM%" "%SLOWMO%" "%Rec_orig_detail%" "%Noise%" "%Details%"
) else (
    D:
    echo THE END!
)

goto :eof

REM LOGIC TO FIND THE FIRST VALID OUTPUT FOLDER
:NewOutputDir
set "counter=1"

:CheckDir
if exist "%Base_Dir%\Output_%Sel_model% (!counter!)\" (
    set /a counter+=1
    goto CheckDir
)

set "output_dir=%Base_Dir%\Output_%Sel_model% (!counter!)"
echo Creating new folder "!output_dir!"...
mkdir "!output_dir!"

exit /b
