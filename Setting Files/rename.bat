cd C:\Users\vidye\OneDrive\Desktop\PythonFile\AI\images
setlocal enabledelayedexpansion
set i=1
for %%f in (*.jpg) do (
    ren "%%f" "!i!.jpg"
    set /a i+=1
)
