#define AppName "NovaCode IDE"
#define AppVersion "1.0.0"

[Setup]
AppId=NovaCodeIDE
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=NovaCode
AppPublisherURL=https://github.com/programador777lolxddd-dot/NovaCode
AppSupportURL=https://github.com/programador777lolxddd-dot/NovaCode/issues
DefaultDirName={localappdata}\Programs\NovaCode
DefaultGroupName=NovaCode
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=NovaCode-Setup
SetupIconFile=novacode.ico
UninstallDisplayIcon={app}\novacode.ico
WizardStyle=modern
Compression=lzma2
SolidCompression=yes
LicenseFile=..\LICENSE

[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"

[Tasks]
Name: "desktopicon"; Description: "Crear acceso directo en el escritorio"; Flags: unchecked

[Files]
Source: "..\novacode_ide.html"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\LICENSE"; DestDir: "{app}"; Flags: ignoreversion
Source: "novacode.ico"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\NovaCode IDE"; Filename: "{app}\novacode_ide.html"; IconFilename: "{app}\novacode.ico"
Name: "{group}\Desinstalar NovaCode"; Filename: "{uninstallexe}"; IconFilename: "{app}\novacode.ico"
Name: "{autodesktop}\NovaCode IDE"; Filename: "{app}\novacode_ide.html"; IconFilename: "{app}\novacode.ico"; Tasks: desktopicon

[Run]
Filename: "{app}\novacode_ide.html"; Description: "Abrir NovaCode IDE"; Flags: shellexec postinstall skipifsilent nowait

[Code]
procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  ErrorCode: Integer;
begin
  if (CurUninstallStep = usPostUninstall) and not UninstallSilent then
  begin
    if MsgBox('Lo sentimos mucho que borres la app, en el repositorio de GitHub haz un Issue si algo paso.' + #13#10 + #13#10 + '¿Quieres abrir GitHub Issues?', mbInformation, MB_YESNO) = IDYES then
      ShellExec('open', 'https://github.com/programador777lolxddd-dot/NovaCode/issues', '', '', SW_SHOWNORMAL, ewNoWait, ErrorCode);
  end;
end;
