"""Palette-driven styling for the new 50th desktop workspace."""


def main_window_style(palette):
    from appearance35 import _mix, _safe_surface

    c=palette
    sub=_safe_surface(c['bg'],_mix(c['bg'],c['text'],.025),c['text'])
    hair=_mix(c['bg'],c['text'],.15)
    strong=_safe_surface(c['bg'],_mix(c['bg'],c['accent_raw'],.11),c['text'])
    from pathlib import Path
    import sys
    asset=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets'
    from PySide6.QtGui import QColor
    color='light' if QColor(c['accent_text']).lightness()>127 else 'dark'
    check=(asset/f'Check50-{color}.png').as_posix()
    tokens={**c,'check':check,'sub':sub,'hair':hair,'strong':strong}
    style="""
    QDialog#orbitMainWindow,QDialog#orbitPreferences {background:@bg;}
    QDialog#orbitMainWindow QWidget#dashboard50,QScrollArea#dashboardScroll50,
    QDialog#orbitMainWindow QTabWidget::pane,QDialog#orbitMainWindow QScrollArea {background:transparent;border:0;}
    QDialog#orbitMainWindow QFrame#controlsBar {
        background:@sub;border:0;border-radius:8px;
    }
    QDialog#orbitMainWindow QFrame#navigationSurface {
        background:@sub;border:0;border-radius:10px;
    }
    QDialog#orbitMainWindow QScrollArea#navigationScroll {border:0;background:transparent;}
    QDialog#orbitMainWindow QPushButton,QDialog#orbitPreferences QPushButton {
        background:@raised;color:@text;border:1px solid transparent;border-radius:7px;
        padding:8px 12px;min-height:25px;
    }
    QDialog#orbitMainWindow QPushButton:hover,QDialog#orbitPreferences QPushButton:hover {
        background:@strong;border-color:@hair;
    }
    QDialog#orbitMainWindow QPushButton:pressed,QDialog#orbitPreferences QPushButton:pressed {
        background:@selected;border-color:@focus;
    }
    QDialog#orbitMainWindow QPushButton:focus,QDialog#orbitPreferences QPushButton:focus {
        border:1px solid @focus;
    }
    QDialog#orbitMainWindow QPushButton:disabled,QDialog#orbitPreferences QPushButton:disabled {
        background:@sub;color:@disabled;border-color:transparent;
    }
    QDialog#orbitMainWindow QFrame#navigationSurface QPushButton {
        background:transparent;color:@muted;text-align:center;
        min-height:35px;padding:5px 10px;border-radius:7px;border:1px solid transparent;
    }
    QDialog#orbitMainWindow QFrame#navigationSurface QPushButton:hover {
        background:@raised;color:@text;
    }
    QDialog#orbitMainWindow QFrame#navigationSurface QPushButton:checked {
        background:@strong;color:@text;border-color:@hair;
    }
    QDialog#orbitMainWindow QFrame#navigationSurface QPushButton:focus {border-color:@focus;}
    QDialog#orbitMainWindow QListWidget#historyList {
        background:@sub;border:0;border-radius:8px;padding:5px 3px;outline:0;
    }
    QDialog#orbitMainWindow QListWidget#historyList::item {
        background:transparent;border:0;margin:0;padding:0;
    }
    QDialog#orbitMainWindow QSplitter::handle {background:@hair;}
    QDialog#orbitMainWindow QSplitter::handle:hover {background:@focus;}
    QDialog#orbitMainWindow QFrame#historyDetail50 {background:transparent;border:0;}
    QDialog#orbitMainWindow QFrame#historyComparison50 {background:@sub;border:0;border-radius:8px;}
    QDialog#orbitMainWindow QFrame#dashboardMetric50 {background:@sub;border:1px solid @hair;border-radius:10px;}
    QDialog#orbitMainWindow QLabel#dashboardCaption50 {color:@muted;}
    QDialog#orbitMainWindow QLabel#dashboardSection50,QDialog#orbitMainWindow QLabel#dashboardValue50,
    QDialog#orbitMainWindow QLabel#dashboardTitle50 {color:@text;}
    QDialog#orbitMainWindow QPushButton#dashboardActivity50 {
        text-align:left;background:transparent;border:0;border-bottom:1px solid @hair;border-radius:0;
        padding:9px 9px;
    }
    QDialog#orbitMainWindow QPushButton#dashboardActivity50:hover {background:@sub;}
    QDialog#orbitMainWindow QPushButton#dashboardActivity50:pressed {background:@strong;}
    QDialog#orbitMainWindow QPushButton#dashboardActivity50:focus {border:1px solid @focus;}
    QDialog#orbitMainWindow QPushButton#dashboardHistoryLink50,QDialog#orbitMainWindow QPushButton#disclosure {
        background:transparent;border:1px solid @hair;color:@accent;padding:7px 11px;
    }
    QDialog#orbitMainWindow QPushButton#disclosure {text-align:left;min-height:31px;}
    QDialog#orbitMainWindow QPushButton#dashboardHistoryLink50:hover,QDialog#orbitMainWindow QPushButton#disclosure:hover {
        background:@strong;
    }
    QDialog#orbitMainWindow QFrame#usagePanel {background:transparent;border:0;}
    QDialog#orbitMainWindow QFrame#usageLimitRow48 {
        background:@sub;border:1px solid @hair;border-radius:10px;
    }
    QDialog#orbitMainWindow QPlainTextEdit {background:@sub;border:1px solid @hair;border-radius:7px;padding:10px;}
    QDialog#orbitMainWindow QScrollBar:vertical,QDialog#orbitPreferences QScrollBar:vertical {
        background:transparent;width:8px;margin:2px 0;
    }
    QDialog#orbitMainWindow QScrollBar::handle:vertical,QDialog#orbitPreferences QScrollBar::handle:vertical {
        background:@hair;min-height:32px;border-radius:4px;
    }
    QDialog#orbitMainWindow QScrollBar::handle:vertical:hover,QDialog#orbitPreferences QScrollBar::handle:vertical:hover {
        background:@muted;
    }
    QDialog#orbitPreferences QWidget#settingsCanvas,QDialog#orbitMainWindow QWidget#workspacePanel {background:transparent;}
    QDialog#orbitPreferences QLabel#settingsSection,QDialog#orbitMainWindow QLabel#workspaceSection {color:@text;}
    QDialog#orbitPreferences QLabel#settingsHint,QDialog#orbitMainWindow QLabel#workspaceMeta {color:@muted;}
    QDialog#orbitPreferences QFrame#settingsDivider,QDialog#orbitMainWindow QFrame#workspaceDivider {
        background:@hair;border:0;
    }
    QDialog#orbitPreferences QCheckBox::indicator:checked {
        background:@accent;border:1px solid @accent;image:url("@check");
    }
    QDialog#orbitPreferences QCheckBox::indicator:unchecked {
        background:@sub;border:1px solid @muted;
    }
    QDialog#orbitPreferences QCheckBox:focus {border:1px solid @focus;border-radius:6px;}
    QDialog#orbitPreferences QTabWidget#settingsTabs::pane,QDialog#orbitMainWindow QTabWidget#workspaceTabs::pane {border:0;}
    QDialog#orbitPreferences QTabBar::tab,QDialog#orbitMainWindow QTabWidget#workspaceTabs QTabBar::tab {
        background:transparent;border:0;border-bottom:2px solid @hair;color:@muted;padding:10px 14px;
    }
    QDialog#orbitPreferences QTabBar::tab:selected,QDialog#orbitMainWindow QTabWidget#workspaceTabs QTabBar::tab:selected {
        background:transparent;border:0;border-bottom:2px solid @focus;color:@text;
    }
    QDialog#orbitMainWindow QListWidget#workspaceRecords {
        background:@sub;border:0;border-radius:8px;padding:3px;outline:0;
    }
    QDialog#orbitMainWindow QListWidget#workspaceRecords::item {
        border:0;padding:9px 10px;border-radius:6px;
    }
    QDialog#orbitLocation50,QDialog#orbitUpdate50 {background:@bg;}
    QDialog#orbitLocation50 QScrollArea,QDialog#orbitUpdate50 QScrollArea {background:transparent;border:0;}
    QDialog#orbitLocation50 QLabel#dialogCaption50,QDialog#orbitUpdate50 QLabel#dialogCaption50 {color:@muted;}
    QDialog#orbitUpdate50 QLabel#dialogTitle50 {color:@text;padding:4px 0;font-weight:700;}
    QDialog#orbitUpdate50 QPushButton#updatePrimary50 {background:@strong;border:1px solid @focus;border-radius:7px;}
    QDialog#orbitLocation50 QListWidget#locationMatches50 {
        background:@sub;border:0;border-radius:8px;padding:4px;
    }
    QDialog#orbitLocation50 QListWidget#locationMatches50::item {
        padding:8px 10px;border-radius:6px;
    }
    QDialog#orbitMainWindow QWidget#workspaceComparison {background:@sub;border:0;border-radius:8px;}
    """
    import re
    return re.sub(r'@([a-z]+)',lambda match:tokens[match[1]],style)
