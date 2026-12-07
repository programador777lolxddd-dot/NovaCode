!macro NSIS_HOOK_POSTINSTALL
  IfSilent nova_theme_done
  IfFileExists "$INSTDIR\installer-theme.txt" nova_theme_done
  StrCpy $0 "dark"
  MessageBox MB_YESNO|MB_ICONQUESTION "¿Quieres usar el tema Nova Dark+?" IDYES nova_theme_save
  StrCpy $0 "light"
  MessageBox MB_YESNO|MB_ICONQUESTION "¿Prefieres Nova Light+?" IDYES nova_theme_save
  StrCpy $0 "monokai"
  MessageBox MB_YESNO|MB_ICONQUESTION "¿Prefieres Monokai? Selecciona No para Dracula." IDYES nova_theme_save
  StrCpy $0 "dracula"
  nova_theme_save:
  FileOpen $1 "$INSTDIR\installer-theme.txt" w
  IfErrors nova_theme_done
  FileWrite $1 "$0"
  FileClose $1
  nova_theme_done:
!macroend

!macro NSIS_HOOK_PREUNINSTALL
  Delete "$INSTDIR\installer-theme.txt"
!macroend

!macro NSIS_HOOK_POSTUNINSTALL
  IfSilent novacode_feedback_done
  MessageBox MB_YESNO|MB_ICONINFORMATION "Lo sentimos mucho que borres la app, en el repositorio de GitHub haz un Issue si algo paso.$\r$\n$\r$\n¿Quieres abrir GitHub Issues?" IDNO novacode_feedback_done
  ExecShell "open" "https://github.com/programador777lolxddd-dot/NovaCode/issues"
  novacode_feedback_done:
!macroend
