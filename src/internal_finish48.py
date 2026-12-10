"""Main-app surface hierarchy, scoped away from desktop notifications and artwork."""
def main_window_style(palette):
    c=palette
    return '''
    QDialog#orbitMainWindow {background:BG;}
    QDialog#orbitPreferences {background:BG;}
    QDialog#orbitMainWindow QPushButton {background:RAISED;border:1px solid transparent;border-radius:10px;padding:8px 12px;}
    QDialog#orbitMainWindow QPushButton:hover {background:SELECTED;}
    QDialog#orbitMainWindow QPushButton:focus {border:1px solid FOCUS;}
    QDialog#orbitMainWindow QFrame#windowHeader QPushButton {background:transparent;border:1px solid transparent;padding:0;}
    QDialog#orbitMainWindow QFrame#windowHeader QPushButton:hover {background:RAISED;}
    QDialog#orbitMainWindow QFrame#windowHeader QPushButton:focus {border:1px solid FOCUS;}
    QDialog#orbitMainWindow QFrame#windowHeader QPushButton#windowSettings {padding:7px 14px;min-height:24px;border:1px solid BORDER;border-radius:8px;}
    QDialog#orbitMainWindow QFrame#windowHeader QPushButton#windowSettings:hover,
    QDialog#orbitMainWindow QFrame#windowHeader QPushButton#windowSettings:focus {background:RAISED;border-color:FOCUS;}
    QDialog#orbitMainWindow QFrame#windowHeader QPushButton#windowSettings:checked {background:SELECTED;border-color:FOCUS;}
    QDialog#orbitPreferences QPushButton {border-radius:10px;}
    QDialog#orbitMainWindow QFrame#navigationSurface {background:SURFACE;border:1px solid BORDER;border-radius:14px;}
    QDialog#orbitMainWindow QFrame#navigationSurface QPushButton {background:transparent;border:0;border-left:3px solid transparent;border-radius:8px;min-height:44px;text-align:left;padding:0 12px;}
    QDialog#orbitMainWindow QFrame#navigationSurface QPushButton:hover {background:RAISED;}
    QDialog#orbitMainWindow QFrame#navigationSurface QPushButton:checked {background:SELECTED;color:TEXT;border-left:3px solid FOCUS;}
    QDialog#orbitMainWindow QFrame#navigationSurface QPushButton:focus {border:1px solid FOCUS;}
    QDialog#orbitMainWindow QFrame#controlsBar {background:transparent;border:0;border-bottom:1px solid BORDER;border-radius:0;}
    QDialog#orbitMainWindow QTabWidget::pane {border:0;}
    QDialog#orbitMainWindow QListWidget#historyList {background:SURFACE;border:1px solid BORDER;border-radius:14px;padding:8px;}
    QDialog#orbitMainWindow QListWidget#historyList::item {padding:16px 12px;margin:3px 0;border:0;border-radius:8px;}
    QDialog#orbitMainWindow QListWidget#historyList::item:selected {background:SELECTED;border-left:3px solid FOCUS;border-radius:8px;}
    QDialog#orbitMainWindow QFrame#eventCard {background:SURFACE;border:1px solid BORDER;border-radius:14px;}
    QDialog#orbitMainWindow QFrame#usagePanel {background:SURFACE;border:0;border-radius:12px;}
    QDialog#orbitMainWindow QPushButton#disclosure {background:transparent;border:1px solid transparent;border-radius:6px;text-align:left;padding:10px 6px;}
    QDialog#orbitMainWindow QPushButton#disclosure:hover {background:RAISED;}
    QDialog#orbitMainWindow QPushButton#disclosure:focus {border:1px solid FOCUS;}
    QDialog#orbitMainWindow QWidget#workspacePanel QTabWidget::pane {border:0;}
    QDialog#orbitMainWindow QWidget#workspacePanel QPushButton {border-radius:8px;}
    QDialog#orbitMainWindow QListWidget#workspaceRecords {background:transparent;border:0;padding:4px 0;}
    QDialog#orbitMainWindow QListWidget#workspaceRecords::item {border:0;border-radius:8px;padding:10px;}
    '''.replace('SELECTED',c['selected']).replace('SURFACE',c['surface']).replace('BORDER',c['border']).replace('FOCUS',c['focus']).replace('RAISED',c['raised']).replace('TEXT',c['text']).replace('BG',c['bg'])
