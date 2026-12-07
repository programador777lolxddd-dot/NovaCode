#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

#[tauri::command]
fn installer_theme() -> Option<String> {
    let exe = std::env::current_exe().ok()?;
    let file = exe.parent()?.join("installer-theme.txt");
    let value = std::fs::read_to_string(file).ok()?;
    match value.trim() {
        "dark" | "light" | "monokai" | "dracula" => Some(value.trim().to_owned()),
        _ => None,
    }
}

fn main() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![installer_theme])
        .run(tauri::generate_context!())
        .expect("Error al iniciar NovaCode");
}
