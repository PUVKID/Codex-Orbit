"""Bundled Unicode emoji images, independent of operating-system emoji fonts."""
from pathlib import Path
from functools import lru_cache
import json,sys,html,re
from PySide6.QtCore import Qt,QEvent,QUrl
from PySide6.QtWidgets import QLabel,QTextEdit,QApplication,QStyledItemDelegate,QStyleOptionViewItem,QStyle
from PySide6.QtGui import QTextCursor,QTextImageFormat,QTextFormat,QPixmap,QTextDocument,QPalette

@lru_cache(maxsize=256)
def emoji_pixmap(sequence,size=20):
    node=catalog()
    for character in sequence:
        node=node.get(character,{})
    url=node.get(None)
    if not url:return QPixmap()
    picture=QPixmap(QUrl(url).toLocalFile())
    if picture.isNull():return picture
    picture=picture.scaled(size*3,size*3,Qt.AspectRatioMode.KeepAspectRatio,Qt.TransformationMode.SmoothTransformation)
    picture.setDevicePixelRatio(3)
    return picture

@lru_cache(maxsize=1)
def catalog():
    folder=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))/'assets/emoji17'
    data=json.loads((folder/'index.json').read_bytes());trie={}
    for sequence,name in data['sequences'].items():
        node=trie
        for character in sequence:node=node.setdefault(character,{})
        node[None]=(folder/name).as_uri()
    return trie

def emoji_html(text,size=20,rich=False):
    """Longest Unicode sequence first: ZWJ, flags and skin tones stay together."""
    trie=catalog();replaced=0
    def segment(value):
        nonlocal replaced
        result=[];i=0;plain=[]
        def flush():
            if plain:result.append(html.escape(''.join(plain)).replace('\n','<br>'));plain.clear()
        while i<len(value):
            node=trie;j=i;best=None
            while j<len(value) and value[j] in node:
                node=node[value[j]];j+=1
                if None in node:best=(j,node[None])
            if best:
                end,url=best
                # Explicit text presentation is not an emoji request.
                if end<len(value) and value[end]=='\ufe0e':plain.extend(value[i:end+1]);i=end+1;continue
                flush();original=value[i:end]
                result.append(f'<img src="{url}" width="{size}" height="{size}" alt="{html.escape(original,quote=True)}" style="vertical-align:middle">')
                replaced+=1;i=end
            else:plain.append(value[i]);i+=1
        flush();return ''.join(result)
    if rich:
        # Existing trusted application markup is retained. Text is decoded once.
        parts=re.split(r'(<[^>]*>)',text)
        output=''.join(part if part.startswith('<') else segment(html.unescape(part)) for part in parts)
    else:output=segment(text)
    return output,replaced

class EmojiLabel(QLabel):
    def __init__(self,*args,**kwargs):
        self._emoji_ready=False;self._source='';self._source_format=Qt.TextFormat.AutoText;self._has_picture=False
        super().__init__(*args,**kwargs)
        self._source=super().text();self._emoji_ready=True;self._render()

    def text(self):return self._source if self._emoji_ready else super().text()

    def setText(self,text):
        self._source=str(text);self._has_picture=False
        if self._emoji_ready:self._render()
        else:super().setText(text)

    def setTextFormat(self,value):
        self._source_format=value
        if self._emoji_ready:self._render()
        else:super().setTextFormat(value)

    def _render(self):
        if self._has_picture:return
        rich=self._source_format==Qt.TextFormat.RichText or (self._source_format==Qt.TextFormat.AutoText and bool(re.search(r'<(?:b|p|span|div|br|small|strong)\b',self._source)))
        rendered,count=emoji_html(self._source,max(14,self.fontMetrics().height()),rich)
        super().setTextFormat(Qt.TextFormat.RichText if count else self._source_format)
        super().setText(rendered if count else self._source)

    def changeEvent(self,event):
        super().changeEvent(event)
        if self._emoji_ready and event.type()==QEvent.Type.FontChange:self._render()

    def setPixmap(self,pixmap):
        self._source='';self._has_picture=True;super().setPixmap(pixmap)

    def clear(self):
        self._source='';self._has_picture=False;super().clear()


class EmojiListDelegate(QStyledItemDelegate):
    """Draw actual title and status emoji over the list's native selection style."""
    def paint(self, painter, option, index):
        item = QStyleOptionViewItem(option)
        self.initStyleOption(item,index)
        height = item.fontMetrics.height()
        # Qt changes display newlines into Unicode line separators in this option.
        text = item.text.replace('\u2028', '\n')
        html_text, count = emoji_html(text, max(12,height-2))
        if not count:
            super().paint(painter,option,index)
            return
        style = item.widget.style() if item.widget else QApplication.style()
        rect = style.subElementRect(QStyle.SubElement.SE_ItemViewItemText,item,item.widget)
        content = QTextDocument()
        content.setDocumentMargin(0)
        content.setDefaultFont(item.font)
        role = QPalette.ColorRole.HighlightedText if item.state & QStyle.StateFlag.State_Selected else QPalette.ColorRole.Text
        ink = item.palette.color(role).name()
        content.setDefaultStyleSheet(f'body {{ color: {ink}; }}')
        content.setHtml(f'<body>{html_text}</body>')
        content.setTextWidth(max(1,rect.width()))
        item.text = ''
        style.drawControl(QStyle.ControlElement.CE_ItemViewItem,item,painter,item.widget)
        painter.save()
        try:
            painter.setClipRect(rect)
            painter.translate(rect.left(),rect.top()+max(0,(rect.height()-content.size().height())/2))
            content.drawContents(painter)
        finally:
            painter.restore()


class EmojiTextEdit(QTextEdit):
    """Expandable plain-text explanations with image emoji and exact text copying."""
    def setPlainText(self,text):
        text=str(text);self.clear();cursor=self.textCursor();trie=catalog();i=0;plain=[]
        def flush():
            if plain:cursor.insertText(''.join(plain));plain.clear()
        while i<len(text):
            node=trie;j=i;best=None
            while j<len(text) and text[j] in node:
                node=node[text[j]];j+=1
                if None in node:best=(j,node[None])
            if best and not (best[0]<len(text) and text[best[0]]=='\ufe0e'):
                flush();end,url=best;image=QTextImageFormat();image.setName(url)
                image.setWidth(max(14,self.fontMetrics().height()));image.setHeight(max(14,self.fontMetrics().height()))
                image.setProperty(QTextFormat.Property.UserProperty,text[i:end]);cursor.insertImage(image);i=end
            else:plain.append(text[i]);i+=1
        flush();cursor.movePosition(QTextCursor.MoveOperation.Start);self.setTextCursor(cursor)

    def _plain_range(self,start,end):
        result=[];cursor=QTextCursor(self.document());cursor.setPosition(start)
        while cursor.position()<end:
            before=cursor.position();cursor.movePosition(QTextCursor.MoveOperation.NextCharacter,QTextCursor.MoveMode.KeepAnchor)
            if cursor.position()==before:break
            value=cursor.selectedText().replace('\u2029','\n')
            if value=='\ufffc':value=cursor.charFormat().property(QTextFormat.Property.UserProperty) or value
            result.append(value);cursor.clearSelection()
        return ''.join(result)

    def toPlainText(self):return self._plain_range(0,self.document().characterCount()-1)

    def copy(self):
        cursor=self.textCursor()
        if cursor.hasSelection():QApplication.clipboard().setText(self._plain_range(cursor.selectionStart(),cursor.selectionEnd()))

    def appendPlainText(self,text):self.setPlainText(self.toPlainText()+'\n'+str(text))

    def setMaximumBlockCount(self,count):self.document().setMaximumBlockCount(count)
