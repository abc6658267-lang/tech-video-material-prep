@echo off
setlocal
cd /d "%~dp0"
if not exist blender mkdir blender
if not exist "blender\D1.mp4" (
  copy /b parts\D1.mp4.00+parts\D1.mp4.01+parts\D1.mp4.02+parts\D1.mp4.03+parts\D1.mp4.04+parts\D1.mp4.05+parts\D1.mp4.06+parts\D1.mp4.07+parts\D1.mp4.08 "blender\D1.mp4" >nul || goto fail
)
for %%A in ("blender\D1.mp4") do if not "%%~zA"=="30191512" goto fail
if not exist "blender\D2.mp4" (
  copy /b parts\D2.mp4.00+parts\D2.mp4.01+parts\D2.mp4.02+parts\D2.mp4.03+parts\D2.mp4.04+parts\D2.mp4.05+parts\D2.mp4.06 "blender\D2.mp4" >nul || goto fail
)
for %%A in ("blender\D2.mp4") do if not "%%~zA"=="23450276" goto fail
if not exist "blender\D3.mp4" (
  copy /b parts\D3.mp4.00+parts\D3.mp4.01+parts\D3.mp4.02+parts\D3.mp4.03+parts\D3.mp4.04+parts\D3.mp4.05+parts\D3.mp4.06+parts\D3.mp4.07 "blender\D3.mp4" >nul || goto fail
)
for %%A in ("blender\D3.mp4") do if not "%%~zA"=="28000679" goto fail
echo Done. Open the blender folder.
pause
exit /b 0
:fail
echo Check the extracted parts and any existing MP4 files.
pause
exit /b 1
