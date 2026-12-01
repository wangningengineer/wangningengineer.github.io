# -*- coding: utf-8 -*-
"""Patch i18n/damascus-support.json for 1.1.0: new keys, updated copy,
video captions. Run:  python tools/update_pack_110.py  (from repo root)"""
import json
from pathlib import Path

PACK = Path(__file__).resolve().parents[1] / "i18n" / "damascus-support.json"
data = json.loads(PACK.read_text(encoding="utf-8"))

# --- video captions (page demo uses VTT tracks, video itself caption-free) ---
data["asset_dir"] = "damascus-maker/assets"
data["caption_cues"] = [
    ["00:00:00.000", "00:00:08.000"],
    ["00:00:08.000", "00:00:16.000"],
    ["00:00:16.000", "00:00:24.000"],
    ["00:00:24.000", "00:00:32.000"],
    ["00:00:32.000", "00:00:40.000"],
    ["00:00:40.000", "00:00:48.000"],
    ["00:00:48.000", "00:00:56.000"],
    ["00:00:56.000", "00:01:04.000"],
    ["00:01:04.000", "00:01:10.000"],
]

captions = {
    "en": [
        "Stack your layers — set width, thickness and layer count.",
        "Fold and stack — the pattern preview updates live.",
        "Cut at an angle, pick the sections, assemble.",
        "Browse variants side by side — apply the best one.",
        "Save recipes with thumbnails to your local library.",
        "New in 1.1.0 — a Help tab with interactive 3D scenes.",
        "See how each forging step works in 3D.",
        "Angled cut and assemble, explained in 3D.",
        "Damascus Maker — offline, no account, no ads.",
    ],
    "de": [
        "Staple deine Lagen — Breite, Dicke und Lagenzahl einstellen.",
        "Falten und stapeln — die Mustervorschau aktualisiert sich live.",
        "Im Winkel schneiden, Abschnitte wählen, zusammensetzen.",
        "Varianten nebeneinander vergleichen — die beste übernehmen.",
        "Rezepte mit Vorschaubildern in deiner lokalen Bibliothek speichern.",
        "Neu in 1.1.0 — ein Hilfe-Tab mit interaktiven 3D-Szenen.",
        "Sieh in 3D, wie jeder Schmiedeschritt funktioniert.",
        "Schrägschnitt und Zusammenbau, in 3D erklärt.",
        "Damascus Maker — offline, ohne Konto, ohne Werbung.",
    ],
    "fr": [
        "Empilez vos couches — réglez largeur, épaisseur et nombre de couches.",
        "Pliez et empilez — l'aperçu du motif se met à jour en direct.",
        "Coupez en biais, choisissez les sections, assemblez.",
        "Comparez les variantes côte à côte — appliquez la meilleure.",
        "Enregistrez vos recettes avec miniatures dans votre bibliothèque locale.",
        "Nouveau en 1.1.0 — un onglet Aide avec des scènes 3D interactives.",
        "Voyez en 3D comment chaque étape de forge fonctionne.",
        "Coupe en biais et assemblage, expliqués en 3D.",
        "Damascus Maker — hors ligne, sans compte, sans pub.",
    ],
    "es": [
        "Apila tus capas — ajusta ancho, grosor y número de capas.",
        "Pliega y apila — la vista previa del patrón se actualiza en vivo.",
        "Corta en ángulo, elige las secciones y ensambla.",
        "Compara variantes lado a lado — aplica la mejor.",
        "Guarda recetas con miniaturas en tu biblioteca local.",
        "Nuevo en 1.1.0 — una pestaña de Ayuda con escenas 3D interactivas.",
        "Mira en 3D cómo funciona cada paso de la forja.",
        "Corte en ángulo y ensamblaje, explicados en 3D.",
        "Damascus Maker — sin conexión, sin cuenta, sin anuncios.",
    ],
    "ar": [
        "رصّ طبقاتك — اضبط العرض والسماكة وعدد الطبقات.",
        "اطوِ ورصّ — تتحدّث معاينة النمط مباشرة.",
        "اقطع بزاوية، اختر المقاطع، جمّعها.",
        "قارن البدائل جنبًا إلى جنب — طبّق الأفضل.",
        "احفظ الوصفات مع صور مصغّرة في مكتبتك المحلية.",
        "جديد في 1.1.0 — تبويب مساعدة بمشاهد ثلاثية الأبعاد تفاعلية.",
        "شاهد في ثلاثة أبعاد كيف يجري كل خطوة من خطوات صناعة الشفرة.",
        "القطع المائل والتجميع، مشروحة في ثلاثة أبعاد.",
        "Damascus Maker — دون اتصال، بلا حساب، بلا إعلانات.",
    ],
    "ja": [
        "層を重ねる — 幅・厚み・枚数を設定します。",
        "折り返して重ねる — 模様のプレビューがリアルタイムで更新されます。",
        "斜めに切断し、区画を選んで組み合わせます。",
        "バリエーションを並べて比較 — 最良のものを反映します。",
        "サムネイル付きでレシピをローカルライブラリに保存します。",
        "1.1.0 の新機能 — インタラクティブな 3D シーンのヘルプタブ。",
        "鍛造の各ステップが 3D でどう動くかを見られます。",
        "斜め切断と組み立てを 3D で解説。",
        "Damascus Maker — オフライン、アカウント不要、広告なし。",
    ],
    "ko": [
        "층을 쌓으세요 — 폭, 두께, 층 수를 설정합니다.",
        "접어서 쌓기 — 패턴 미리보기가 실시간으로 업데이트됩니다.",
        "비스듬히 잘라 구간을 고르고 조립합니다.",
        "변형을 나란히 비교 — 가장 좋은 것을 적용하세요.",
        "썸네일과 함께 레시피를 로컬 라이브러리에 저장합니다.",
        "1.1.0의 새 기능 — 인터랙티브 3D 장면이 있는 도움말 탭.",
        "단조의 각 단계가 3D에서 어떻게 작동하는지 확인하세요.",
        "비스듬한 절단과 조립을 3D로 설명합니다.",
        "Damascus Maker — 오프라인, 계정 없음, 광고 없음.",
    ],
}
data["captions"] = captions

F7 = {
    "en": ("Learn the craft in 3D",
           "New: the Help tab walks you through every forging step with "
           "interactive 3D scenes — drag to rotate, pinch to zoom."),
    "de": ("Das Handwerk in 3D lernen",
           "Neu: Der Hilfe-Tab erklärt jeden Schmiedeschritt mit interaktiven "
           "3D-Szenen — drehen durch Ziehen, zoomen durch Pinch."),
    "fr": ("Apprenez le métier en 3D",
           "Nouveau : l'onglet Aide détaille chaque étape de forge avec des "
           "scènes 3D interactives — faites glisser pour tourner, pincez pour zoomer."),
    "es": ("Aprende el oficio en 3D",
           "Nuevo: la pestaña de Ayuda recorre cada paso de la forja con "
           "escenas 3D interactivas — arrastra para girar, pellizca para hacer zoom."),
    "ar": ("تعلّم الصنعة في ثلاثة أبعاد",
           "جديد: تبويب المساعدة يستعرض كل خطوة من خطوات صناعة الشفرة بمشاهد "
           "ثلاثية الأبعاد تفاعلية — اسحب للتدوير وقرّب بإصبعين."),
    "ja": ("3D で工程を学ぶ",
           "新機能：ヘルプタブで鍛造の各ステップをインタラクティブな 3D シーンで解説。"
           "ドラッグで回転、ピンチでズームできます。"),
    "ko": ("3D로 기술 배우기",
           "새 기능: 도움말 탭에서 단조의 각 단계를 인터랙티브 3D 장면으로 설명합니다 — "
           "드래그로 회전, 핀치로 확대/축소."),
}

VIDEO = {
    "en": ("See Damascus Maker in 70 seconds",
           "From stacking the first layers to comparing variants and exporting "
           "the pattern — the whole flow.",
           "Your browser does not support embedded video.", "English"),
    "de": ("Damascus Maker in 70 Sekunden",
           "Vom Stapeln der ersten Lagen bis zum Vergleich der Varianten und "
           "dem Export des Musters — der ganze Ablauf.",
           "Ihr Browser unterstützt kein eingebettetes Video.", "Deutsch"),
    "fr": ("Damascus Maker en 70 secondes",
           "De l'empilement des premières couches à la comparaison des variantes "
           "et à l'export du motif — le parcours complet.",
           "Votre navigateur ne prend pas en charge la vidéo intégrée.", "Français"),
    "es": ("Damascus Maker en 70 segundos",
           "Desde apilar las primeras capas hasta comparar variantes y exportar "
           "el patrón — el flujo completo.",
           "Tu navegador no admite vídeo incrustado.", "Español"),
    "ar": ("شاهد Damascus Maker في 70 ثانية",
           "من رصّ الطبقات الأولى إلى مقارنة البدائل وتصدير النمط — المسار كاملًا.",
           "متصفحك لا يدعم الفيديو المدمج.", "العربية"),
    "ja": ("70 秒で見る Damascus Maker",
           "最初の層を重ねるところから、バリエーションの比較、模様の書き出しまでの流れです。",
           "お使いのブラウザーは埋め込み動画に対応していません。", "日本語"),
    "ko": ("70초로 보는 Damascus Maker",
           "첫 층 쌓기부터 변형 비교, 패턴 내보내기까지의 전체 흐름입니다.",
           "브라우저에서 임베디드 동영상을 지원하지 않습니다.", "한국어"),
}

FC6 = {
    "en": ("Screenshot: Help tab — 3D scene", "Help tab 3D scene screenshot"),
    "de": ("Screenshot: Hilfe-Tab — 3D-Szene", "Screenshot der 3D-Szene im Hilfe-Tab"),
    "fr": ("Capture d'écran : onglet Aide — scène 3D",
           "Capture d'écran de la scène 3D de l'onglet Aide"),
    "es": ("Captura: pestaña de Ayuda — escena 3D",
           "Captura de la escena 3D de la pestaña de Ayuda"),
    "ar": ("لقطة شاشة: تبويب المساعدة — مشهد ثلاثي الأبعاد",
           "لقطة شاشة لمشهد ثلاثي الأبعاد في تبويب المساعدة"),
    "ja": ("スクリーンショット：ヘルプタブ — 3D シーン",
           "ヘルプタブの 3D シーンのスクリーンショット"),
    "ko": ("스크린샷: 도움말 탭 — 3D 장면",
           "도움말 탭 3D 장면 스크린샷"),
}

DESC = {
    "en": "Damascus Maker is an offline iPhone/iPad app to design Damascus-style "
          "pattern recipes with live previews, compare variants side by side, save "
          "to a local library, export PNGs, learn every forging step in interactive "
          "3D, and reference quench tables.",
    "de": "Damascus Maker ist eine Offline-App für iPhone/iPad zum Entwerfen von "
          "Rezepten für Damaszener Muster mit Live-Vorschau, Variantenvergleich, "
          "lokaler Bibliothek, PNG-Export, interaktiven 3D-Erklärungen zu jedem "
          "Schmiedeschritt und Härtetabellen.",
    "fr": "Damascus Maker est une app iPhone/iPad hors ligne pour concevoir des "
          "recettes de motifs damassés avec aperçu en direct, comparer des variantes "
          "côte à côte, les enregistrer dans une bibliothèque locale, exporter des "
          "PNG, apprendre chaque étape de forge en 3D interactive et consulter des "
          "tables de trempe.",
    "es": "Damascus Maker es una app offline para iPhone/iPad para diseñar recetas "
          "de patrones estilo Damasco con vistas previas en vivo, comparar variantes "
          "lado a lado, guardarlas en una biblioteca local, exportar PNG, aprender "
          "cada paso de la forja en 3D interactivo y consultar tablas de temple.",
    "ar": "Damascus Maker تطبيق دون اتصال لآيفون/آيباد لتصميم وصفات أنماط بأسلوب "
          "دمشقي مع معاينات حية، ومقارنة البدائل جنبًا إلى جنب، وحفظها في مكتبة "
          "محلية، وتصدير PNG، وتعلّم كل خطوة من خطوات صناعة الشفرة في ثلاثة أبعاد "
          "تفاعلية، ومراجعة جداول التلطيف.",
    "ja": "Damascus Maker は、ダマスカス風模様のレシピをライブプレビューでデザインできる "
          "オフライン版 iPhone/iPad アプリです。バリエーションの比較、ローカルライブラリへの "
          "保存、PNG 書き出し、3D で学ぶ鍛造ステップ解説、焼入れ表の参照に対応。",
    "ko": "Damascus Maker은 라이브 미리보기로 다마스커스 스타일 패턴 레시피를 디자인하는 "
          "오프라인 iPhone/iPad 앱입니다. 변형 비교, 로컬 라이브러리 저장, PNG 내보내기, "
          "3D 단계별 단조 해설, 담금질 표 참조를 지원합니다.",
}

LEAD_APPEND = {
    "en": " New in 1.1.0: a Help tab that walks you through every forging step "
          "with interactive 3D scenes.",
    "de": " Neu in 1.1.0: ein Hilfe-Tab, der jeden Schmiedeschritt mit "
          "interaktiven 3D-Szenen erklärt.",
    "fr": " Nouveau en 1.1.0 : un onglet Aide qui détaille chaque étape de forge "
          "avec des scènes 3D interactives.",
    "es": " Nuevo en 1.1.0: una pestaña de Ayuda que recorre cada paso de la "
          "forja con escenas 3D interactivas.",
    "ar": " جديد في 1.1.0: تبويب مساعدة يستعرض كل خطوة من خطوات صناعة الشفرة "
          "بمشاهد ثلاثية الأبعاد تفاعلية.",
    "ja": " 1.1.0 の新機能：鍛造の各ステップをインタラクティブな 3D シーンで解説する "
          "ヘルプタブを追加。",
    "ko": " 1.1.0의 새 기능: 단조의 각 단계를 인터랙티브 3D 장면으로 설명하는 "
          "도움말 탭이 추가되었습니다.",
}

for lang in data["strings"]:
    s = data["strings"][lang]
    s["f7t"], s["f7d"] = F7[lang]
    s["video_h2"], s["video_p"], s["video_fallback"], s["track_label"] = VIDEO[lang]
    s["fc6"], s["alt_help3d"] = FC6[lang]
    s["description"] = DESC[lang]
    if not s["lead"].rstrip().endswith("scenes.") and "New in 1.1.0" not in s["lead"]:
        s["lead"] = s["lead"].rstrip() + LEAD_APPEND[lang]

PACK.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8")
print("pack updated: keys per lang =",
      {k: len(v) for k, v in data["strings"].items()})
