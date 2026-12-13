@echo off
REM OBTAINS THE DIMENSIONS OF A FRAME

set "Input_file=D:\Videos\Xuxa\Input-3\frame_0001.png"

for /f "tokens=1,2 delims=x" %%A in ('ffprobe -v error -select_streams v:0 -show_entries "stream=width,height" -of "csv=s=x:p=0" "%Input_file%"') do (
    set "dim_Wid=%%A"
    set "dim_Hei=%%B"
)

echo Width: %dim_Wid%
echo Height: %dim_Hei%