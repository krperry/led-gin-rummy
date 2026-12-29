; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{C398B77F-8004-5860-B216-6434C213D9A7}
AppName=LED Gin Rummy
AppVersion={#AppVersion}
AppVerName=LED Gin Rummy {#AppVersion}
DefaultDirName={autopf}\LED Gin Rummy
DefaultGroupName=LED Gin Rummy
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDGinRummySetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDGinRummy.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDGinRummy\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Gin Rummy"; Filename: "{app}\LEDGinRummy.exe"
Name: "{autodesktop}\LED Gin Rummy"; Filename: "{app}\LEDGinRummy.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDGinRummy.exe"; Description: "&Play LED Gin Rummy now"; Flags: nowait postinstall skipifsilent
