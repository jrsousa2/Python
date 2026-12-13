@echo off
REM IT SEEMS THAT FILTER NEEDS AT LEAST 4 IMAGES TO PROCESS OR IT WON'T DO IT.
setlocal enabledelayedexpansion

REM SET ALL INPUT PARAMETERS (CODE SETS A DEFAULT FOR NO PARAMETER PROVIDED)

REM ENTER HERE THE DEFAULT MODEL
set Default_mod=Proteus

if "%1"=="" (
    set "Sel_model=%Default_mod%"
) else (
    set Sel_model=%1
)

REM SCALING PARAMETER
if "%2"=="" (
    set Scale_factor=1
) else (
    set "Scale_factor=%2"
)

REM SETS THE INPUT SUB-DIRECTORY
if "%3"=="" (
    set "Input_subdir=Input"
    echo Input folder not provided, using "Input"!
) else (
    set "Input_subdir=%3"
)

REM SET THE BASE DIRECTORY
set Base_dir=D:\Videos\Xuxa

REM SET INPUT DIRECTORY
set Input_dir=%Base_Dir%\%Input_subdir%

REM INPUT/OUTPUT IMAGE TYPE
set Ext=png

if "%~6"=="Y" (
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