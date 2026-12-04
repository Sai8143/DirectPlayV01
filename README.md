# DirectPlay 0.1
Offline Bluetooth Classic SPP controller for Windows. Android Java native custom touch view; Windows Go executable or Python receiver. No internet at runtime. No native XInput, HID, USB, game telemetry or analog gamepad yet. Tilt uses accelerometer. Use only trusted paired devices; no app-level authentication. Receiver sends input to foreground window.
## Build
Android: JDK 17, SDK 35, Gradle 8.9, run gradle -p android assembleDebug. Windows: go build -o DirectPlay-Windows.exe windows/receiver.go on Windows. GitHub Actions builds both when workflow is enabled.
## Setup
Pair phone and PC. Windows Bluetooth settings > More Bluetooth settings > COM Ports > Add > Incoming. Note COM number. Some Bluetooth stacks lack incoming SPP. Run DirectPlay-Windows.exe COM5 (replace COM5), or install Python dependencies and run py windows/receiver.py COM5. Open phone app, Connect, grant Bluetooth permission, select PC. Test in Notepad before GTA V story mode. Disconnect before leaving game. No physical tests yet.
## Controls
WASD, mouse camera, Shift, Space, F, Q, R, M, Up, right/left mouse, Space, E, Esc. Driving mode uses digital WASD. Tilt replaces A/D. Configure game bindings as needed.
