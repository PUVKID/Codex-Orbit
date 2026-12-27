# Full comparison

[Index](README.md) · [Previous](part-021.md)

```diff
-             clock_text, weather_text, location_text, text_scale=1.0, weather_extras=(), weather_metrics=None):
+             clock_text, weather_text, location_text, text_scale=1.0, weather_extras=(), weather_metrics=None,reduced_motion=False):
         dpr = painter.device().devicePixelRatioF()
         from design_names48 import display_design_name
         title = display_design_name(design)
@@ -447,5 +447,12 @@
         # 모션 이미지는 매번 새로 그리고 정적 정보만 한 장으로 합성합니다.
         painter.drawImage(self.layout['art'], source)
         painter.drawImage(QPointF(0, 0), self.image)
+        # Animate only the small bar over the cached HUD; never rebuild text or
+        # the GPU scene for a shimmer frame. Reduced motion remains static.
+        from usage_meter48 import paint_usage_meter
+        from PySide6.QtWidgets import QApplication
+        frozen_motion=reduced_motion or bool(QApplication.instance().property('orbit_motion_static491'))
+        paint_usage_meter(painter,self.layout['track'],fraction if state=='fresh' else None,colors(),stale=state!='fresh',
+                          stroke_scale=text_scale,phase=0 if frozen_motion else None)
         painter.restore()
         return self.layout
--- before/tests/test_finish491.py
+++ after/tests/test_finish491.py
@@ -0,0 +1,99 @@
+import os,sys,tempfile,json,time,unittest
+from pathlib import Path
+os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
+ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
+from PySide6.QtWidgets import QApplication
+from PySide6.QtGui import QImage,QPainter
+from PySide6.QtCore import QRectF,Qt
+APP=QApplication.instance() or QApplication([])
+from appearance35 import normalize_config,AppearanceDialog
+from theme import configure_appearance,colors,apply_theme
+from notice_format import display_model
+from usage_meter48 import paint_usage_meter
+from emoji_widgets47 import emoji_pixmap,emoji_html
+from visuals import desktop_widget_layout
+
+class FinishTests(unittest.TestCase):
+    def setUp(self):
+        configure_appearance(None,refresh=False);apply_theme('dark')
+    def test_saved_colors_roundtrip(self):
+        config=normalize_config({'accent':'#EA6944','gradient_mid':'#579CDF','gradient_end':'#B4EB63'})
+        self.assertEqual(normalize_config(json.loads(json.dumps(config))),config)
+        configure_appearance(config,refresh=False)
+        self.assertEqual(colors()['gradient_end'],'#B4EB63')
+        self.assertEqual(normalize_config({'accent':'#38D9FF'})['accent'],'#38D9FF')
+        with self.assertRaises(ValueError):normalize_config({'gradient_mid':'not-a-color'})
+    def test_gradient_labels_twenty_languages(self):
+        from gradient_labels491 import LABELS,KEYS,translated_label
+        from locale_catalog48 import LANGUAGES
+        self.assertEqual(set(LABELS),{code for code,_ in LANGUAGES})
+        for language in LABELS:
+            self.assertEqual(len(LABELS[language]),3)
+            for key in KEYS:
+                self.assertTrue(translated_label(language,key))
+                if language!='ko':self.assertNotEqual(translated_label(language,key),key)
+        for language in LABELS:
+            dialog=AppearanceDialog(None,lambda candidate:True,language=language)
+            self.assertEqual(dialog.fields['gradient_mid'].accessibleName(),LABELS[language][1]+' HEX')
+            self.assertEqual(dialog.candidate()['gradient_end'],'#FF7EBD')
+            dialog.close();dialog.deleteLater()
+    def test_original_model_versions(self):
+        for model in ('gpt-6-astra','gpt-6.1-astra','gpt-6.2-astra','gpt-6.2-sol'):
+            self.assertEqual(display_model(model),'GPT-'+model[4:].rsplit('-',1)[0]+'-'+model.rsplit('-',1)[1].title())
+    def test_colored_emoji_pixels(self):
+        for value in ('☀️','✨','🌍','🌙','⚡','⚖️','🔥','🚀','✅','🔄','👩🏽‍💻'):
+            picture=emoji_pixmap(value,24)
+            self.assertFalse(picture.isNull(),value)
+            self.assertGreater(picture.toImage().sizeInBytes(),0)
+            self.assertIs(emoji_pixmap(value,24),picture)
+        html,count=emoji_html('✅ 🔄 👩🏽‍💻',20)
+        self.assertEqual(count,3);self.assertEqual(html.count('<img '),3)
+    def test_gradient_moves_without_altering_allowance(self):
+        images=[]
+        for phase in (0,.35):
+            image=QImage(240,20,QImage.Format.Format_ARGB32);image.fill(Qt.GlobalColor.transparent)
+            painter=QPainter(image);fill=paint_usage_meter(painter,QRectF(0,0,240,20),.9,colors(),phase=phase);painter.end()
+            self.assertEqual(fill.width(),216)
+            self.assertEqual(image.pixelColor(235,10),QImagePixelTrack(colors()['track']))
+            images.append(bytes(image.constBits()))
+        self.assertNotEqual(*images)
+    def test_compact_layout(self):
+        metrics={'humidity':'96%','precipitation':'0 mm','sunrise':'07:34','sunset':'17:14'}
+        for width,scale in ((220,1.),(300,1.5)):
+            layout=desktop_widget_layout(width,450,'쫑쫑',True,True,text_scale=scale,
+                clock_text='18:28:45',weather_text='3.6°C · 대체로 맑음',fraction=.9,state='fresh',
+                calendar_date='2026/12/10',weather_metrics=metrics,location_text='경기도 · 수원시 · 대한민국')
+            self.assertLessEqual(layout['name_font'].pixelSize(),round(17*scale))
+            self.assertEqual(layout['metric_columns'],2)
+            self.assertFalse(layout['stack_metric_icons'])
+            for rect in (layout['dock'],layout['location'],layout['weather'],layout['usage']):
+                self.assertGreaterEqual(rect.top(),0);self.assertLessEqual(rect.bottom(),450)
+    def test_notice_icons_use_emoji(self):
+        from app import notice_symbol
+        for kind,emoji in (('astra','✨'),('effort:high','🔥'),('fast_on','⚡')):
+            actual=notice_symbol(kind,24).toImage();expected=emoji_pixmap(emoji,24).toImage()
+            self.assertEqual(actual,expected)
+    def test_cached_hud_stale_and_static_reuse(self):
+        from visuals import DesktopOverlayCache
+        from types import SimpleNamespace
+        from datetime import date
+        design=SimpleNamespace(date=date(2026,12,10),title='쫑쫑',accent='#38D9FF',object_id='test')
+        source=QImage(32,32,QImage.Format.Format_ARGB32);source.fill(Qt.GlobalColor.transparent)
+        cache=DesktopOverlayCache()
+        for _ in range(2):
+            image=QImage(220,350,QImage.Format.Format_ARGB32);image.fill(Qt.GlobalColor.transparent)
+            painter=QPainter(image)
+            layout=cache.draw(painter,220,350,source,design,.8,'stale','18:28:45',None,None,reduced_motion=True)
+            painter.end()
+            self.assertEqual(layout['fill'].width(),0)
+            rect=layout['track'];self.assertEqual(image.pixelColor(round(rect.left()+rect.width()*.2),round(rect.center().y())),QImagePixelTrack(colors()['track']))
+            if _==0:layer=cache.image;pixels=bytes(image.constBits())
+            else:
+                self.assertIs(cache.image,layer)
+                self.assertEqual(bytes(image.constBits()),pixels)
+
+def QImagePixelTrack(value):
+    from PySide6.QtGui import QColor
+    return QColor(value)
+
+if __name__=='__main__':unittest.main()
--- before/tools/installer49.iss
+++ after/tools/installer49.iss
@@ -2,14 +2,14 @@
 #define OrbitSourceDir SourcePath
 #endif
 #ifndef OrbitBinaryFile
-#define OrbitBinaryFile "..\배포\4.9.0\CodexOrbit.exe"
+#define OrbitBinaryFile "..\배포\4.9.1\CodexOrbit.exe"
 #endif
 
 [Setup]
 SourceDir={#OrbitSourceDir}
 AppId=CodexOrbit.Desktop
 AppName=Codex Orbit
-AppVersion=4.9.0
+AppVersion=4.9.1
 AppPublisher=Codex Orbit
 DefaultDirName={localappdata}\Programs\CodexOrbit
 DefaultGroupName=Codex Orbit

```
