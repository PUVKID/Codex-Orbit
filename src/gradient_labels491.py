"""Small, explicit addition to the existing twenty-language UI catalogs."""
KEYS=('그라데이션 시작','그라데이션 중간','그라데이션 끝')
LABELS={
 'ko':KEYS,'en':('Gradient start','Gradient middle','Gradient end'),
 'ja':('グラデーションの開始色','グラデーションの中間色','グラデーションの終了色'),
 'zh-Hans':('渐变起始色','渐变中间色','渐变结束色'),
 'zh-Hant':('漸層起始色','漸層中間色','漸層結束色'),
 'es':('Inicio del degradado','Centro del degradado','Final del degradado'),
 'fr':('Début du dégradé','Milieu du dégradé','Fin du dégradé'),
 'de':('Verlauf: Anfang','Verlauf: Mitte','Verlauf: Ende'),
 'pt-BR':('Início do gradiente','Meio do gradiente','Fim do gradiente'),
 'it':('Inizio sfumatura','Centro sfumatura','Fine sfumatura'),
 'ru':('Начало градиента','Середина градиента','Конец градиента'),
 'uk':('Початок градієнта','Середина градієнта','Кінець градієнта'),
 'tr':('Gradyan başlangıcı','Gradyan ortası','Gradyan sonu'),
 'pl':('Początek gradientu','Środek gradientu','Koniec gradientu'),
 'nl':('Begin kleurverloop','Midden kleurverloop','Einde kleurverloop'),
 'id':('Awal gradasi','Tengah gradasi','Akhir gradasi'),
 'vi':('Màu đầu dải chuyển','Màu giữa dải chuyển','Màu cuối dải chuyển'),
 'th':('สีเริ่มต้นของการไล่ระดับ','สีกลางของการไล่ระดับ','สีสิ้นสุดของการไล่ระดับ'),
 'ar':('بداية التدرج','وسط التدرج','نهاية التدرج'),
 'hi':('ग्रेडिएंट की शुरुआत','ग्रेडिएंट का मध्य','ग्रेडिएंट का अंत'),
}

def translated_label(language,key):
    return LABELS[language][KEYS.index(key)] if key in KEYS and language in LABELS else None
