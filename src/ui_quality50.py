"""Check the live desktop dashboard typography and navigation at every locale."""
from PySide6.QtCore import Qt
from PySide6.QtGui import QFontMetricsF, QTextLayout
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QLabel

from i18n import available_languages, get_language, translate as t
from theme import contrast_ratio, colors


def _fit_label(widget):
    text=widget.text()
    if not text or not widget.isVisible() or widget.width()<=0:
        return
    font=widget.font()
    layout=QTextLayout(text,font)
    layout.beginLayout()
    width=widget.contentsRect().width()
    height=0.
    while True:
        line=layout.createLine()
        if not line.isValid():
            break
        line.setLineWidth(width)
        height+=line.height()
        assert line.naturalTextWidth()<=width+1.0, (get_language(),text,width)
    layout.endLayout()
    assert height<=widget.contentsRect().height()+3, (
        get_language(),text,height,widget.contentsRect().height())
    for run in layout.glyphRuns():
        assert 0 not in run.glyphIndexes(),(get_language(),text,'missing text glyph')


def check_dashboard_languages(controller, directory, application):
    app=controller.window
    home=app.dashboard50
    previous_language=get_language()
    previous_scale=controller.settings.values.get('text_scale',100)
    # Source and frozen variants use the same real QWidget routes with synthetic records.
    previous_motion=controller.settings.values.get('reduced_motion',False)
    proof=[]
    try:
        controller.orbit29.option('reduced_motion',True)
        for language,_ in available_languages():
            controller.set_language(language)
            layout_checks=[]
            for scale,width,height in ((100,1120,760),(150,860,760)):
                controller.orbit29.option('text_scale',scale)
                app.resize(width,height)
                controller.orbit29.open_page(app.home_index50)
                app.show()
                application.processEvents()
                home.refresh_recent()
                application.processEvents()
                assert home.heading.text()==t('대시보드')
                assert home.heading.isVisible()
                assert app.home_scroll50.horizontalScrollBar().maximum()==0,(language,scale)
                for label in home.findChildren(QLabel):
                    _fit_label(label)
                button=controller.orbit29.home_button
                assert button.isVisible() and button.isChecked()
                assert button.fontMetrics().horizontalAdvance(button.text())<=button.width()-32,(language,scale,button.text())
                assert all(contrast_ratio(colors()['text'],colors()[surface])>=4.5
                           for surface in ('bg','surface','raised','selected'))
                if scale==100 or language in ('ko','de','ar','hi','th'):
                    assert app.grab().save(str(directory/f'{language}-dashboard-{scale}.png'))
                layout_checks.append(scale)
            controller.orbit29.option('text_scale',100)
            app.resize(1120,760)
            QTest.mouseClick(home.open_history,Qt.MouseButton.LeftButton)
            application.processEvents()
            assert app.tabs.currentIndex()==0,(language,'open history')
            assert app.history.count()>0 and app.history.visualItemRect(app.history.item(0)).isValid(),language
            assert app.history.viewport().width()>0
            assert app.history.horizontalScrollBar().maximum()==0
            expected=Qt.LayoutDirection.RightToLeft if language=='ar' else Qt.LayoutDirection.LeftToRight
            assert app.layoutDirection()==expected
            if language in ('ko','ar','de'):
                assert app.grab().save(str(directory/f'{language}-history-500.png'))
            proof.append({'language':language,'text_scales':layout_checks,
                          'history_navigation':True,'rtl':language=='ar'})
    finally:
        controller.orbit29.option('reduced_motion',previous_motion)
        controller.orbit29.option('text_scale',previous_scale)
        controller.set_language(previous_language)
    assert len(proof)==20
    return proof
