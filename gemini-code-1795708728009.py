html_final = '''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0" />
  <title>Tele2WA Studio — محوّل ملصقات تيليجرام إلى واتساب</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&display=swap" rel="stylesheet" />
  <script src="https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/lottie-web@5.12.2/build/player/lottie.min.js"></script>
  <style>
    :root {
      --bg: #0b141a;
      --surface: #111b21;
      --surface-2: #1f2c34;
      --surface-3: #2a3942;
      --border: rgba(255, 255, 255, 0.08);
      --text: #e9edef;
      --muted: #8696a0;
      --wa: #25d366;
      --wa-dark: #00a884;
      --tg: #2aabee;
      --danger: #f15c6d;
      --warn: #ffb020;
      --radius: 16px;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: 'Cairo', system-ui, -apple-system, sans-serif;
    }

    body {
      background: var(--bg);
      color: var(--text);
      min-height: 100vh;
      line-height: 1.6;
      padding-bottom: 48px;
    }

    header {
      background: linear-gradient(180deg, rgba(0, 168, 132, 0.14) 0%, rgba(11, 20, 26, 0) 100%);
      border-bottom: 1px solid var(--border);
      padding: 18px 20px;
      position: sticky;
      top: 0;
      z-index: 40;
      backdrop-filter: blur(14px);
    }

    .header-inner {
      max-width: 1180px;
      margin: 0 auto;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .brand-logo {
      width: 44px;
      height: 44px;
      border-radius: 13px;
      background: linear-gradient(135deg, var(--tg), var(--wa));
      display: grid;
      place-items: center;
      font-weight: 900;
      font-size: 18px;
      color: #06130c;
      box-shadow: 0 8px 24px rgba(37, 211, 102, 0.25);
      flex-shrink: 0;
    }

    .brand h1 {
      font-size: 1.18rem;
      font-weight: 800;
      letter-spacing: -0.2px;
    }

    .brand p {
      font-size: 0.8rem;
      color: var(--muted);
    }

    .badge-row {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }

    .pill {
      background: var(--surface-2);
      border: 1px solid var(--border);
      padding: 5px 11px;
      border-radius: 999px;
      font-size: 0.76rem;
      color: var(--text);
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .pill .dot {
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: var(--wa);
    }

    .container {
      max-width: 1180px;
      margin: 22px auto 0;
      padding: 0 16px;
    }

    .tabs {
      display: flex;
      gap: 8px;
      background: var(--surface);
      padding: 6px;
      border-radius: 14px;
      border: 1px solid var(--border);
      margin-bottom: 20px;
      overflow-x: auto;
    }

    .tab-btn {
      flex: 1;
      min-width: 150px;
      background: transparent;
      border: none;
      color: var(--muted);
      padding: 10px 14px;
      border-radius: 10px;
      font-size: 0.9rem;
      font-weight: 700;
      cursor: pointer;
      transition: all 0.2s;
      white-space: nowrap;
    }

    .tab-btn.active {
      background: var(--surface-3);
      color: var(--wa);
      box-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
    }

    .grid {
      display: grid;
      grid-template-columns: 1.35fr 0.85fr;
      gap: 20px;
      align-items: start;
    }

    @media (max-width: 920px) {
      .grid {
        grid-template-columns: 1fr;
      }
    }

    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 20px;
      margin-bottom: 18px;
    }

    .card-title {
      font-size: 1.02rem;
      font-weight: 800;
      margin-bottom: 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .dropzone {
      border: 2px dashed rgba(37, 211, 102, 0.42);
      background: linear-gradient(180deg, rgba(37, 211, 102, 0.05) 0%, rgba(42, 171, 238, 0.04) 100%);
      border-radius: 16px;
      padding: 28px 18px;
      text-align: center;
      cursor: pointer;
      transition: all 0.22s ease;
      position: relative;
    }

    .dropzone:hover, .dropzone.dragover {
      border-color: var(--wa);
      background: rgba(37, 211, 102, 0.11);
      transform: translateY(-1px);
    }

    .drop-icon {
      width: 56px;
      height: 56px;
      margin: 0 auto 12px;
      border-radius: 16px;
      background: rgba(37, 211, 102, 0.14);
      color: var(--wa);
      display: grid;
      place-items: center;
      font-size: 26px;
    }

    .dropzone h3 {
      font-size: 1.05rem;
      font-weight: 800;
      margin-bottom: 4px;
    }

    .dropzone p {
      font-size: 0.84rem;
      color: var(--muted);
      max-width: 480px;
      margin: 0 auto 14px;
    }

    .btn-row {
      display: flex;
      gap: 10px;
      justify-content: center;
      flex-wrap: wrap;
    }

    .btn {
      border: none;
      border-radius: 11px;
      padding: 10px 18px;
      font-size: 0.88rem;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      transition: all 0.18s ease;
      text-decoration: none;
    }

    .btn-primary {
      background: var(--wa);
      color: #051b0e;
    }

    .btn-primary:hover {
      background: #2be470;
      transform: translateY(-1px);
    }

    .btn-secondary {
      background: var(--surface-3);
      color: var(--text);
      border: 1px solid var(--border);
    }

    .btn-secondary:hover {
      background: #344651;
    }

    .btn-tg {
      background: rgba(42, 171, 238, 0.16);
      color: #6bc8ff;
      border: 1px solid rgba(42, 171, 238, 0.35);
    }

    .btn-danger {
      background: rgba(241, 92, 109, 0.15);
      color: var(--danger);
      border: 1px solid rgba(241, 92, 109, 0.3);
    }

    .btn:disabled {
      opacity: 0.45;
      cursor: not-allowed;
      transform: none;
    }

    .alert-box {
      border-radius: 13px;
      padding: 14px 16px;
      margin-top: 14px;
      font-size: 0.85rem;
      display: none;
    }

    .alert-box.show {
      display: block;
    }

    .alert-warn {
      background: rgba(255, 176, 32, 0.12);
      border: 1px solid rgba(255, 176, 32, 0.35);
      color: #ffd484;
    }

    .alert-error {
      background: rgba(241, 92, 109, 0.12);
      border: 1px solid rgba(241, 92, 109, 0.35);
      color: #ff9aa5;
    }

    .inspector-bar {
      display: none;
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 12px 14px;
      margin-top: 14px;
      font-size: 0.82rem;
    }

    .inspector-bar.show {
      display: block;
    }

    .inspector-chips {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      margin-top: 8px;
    }

    .chip {
      background: var(--surface-3);
      padding: 3px 10px;
      border-radius: 8px;
      font-weight: 700;
      font-size: 0.78rem;
    }

    .controls-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
      gap: 12px;
    }

    .field label {
      display: block;
      font-size: 0.8rem;
      color: var(--muted);
      margin-bottom: 5px;
      font-weight: 600;
    }

    .field input[type="text"],
    .field select {
      width: 100%;
      background: var(--surface-2);
      border: 1px solid var(--border);
      color: var(--text);
      border-radius: 10px;
      padding: 9px 12px;
      font-size: 0.88rem;
      outline: none;
    }

    .field input[type="text"]:focus,
    .field select:focus {
      border-color: var(--wa);
    }

    .toggle-row {
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      margin-top: 12px;
    }

    .toggle-chip {
      background: var(--surface-2);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 8px 12px;
      font-size: 0.82rem;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;
      user-select: none;
    }

    .toggle-chip input {
      accent-color: var(--wa);
      width: 16px;
      height: 16px;
    }

    .progress-wrap {
      display: none;
      margin-top: 14px;
    }

    .progress-wrap.show {
      display: block;
    }

    .progress-head {
      display: flex;
      justify-content: space-between;
      font-size: 0.82rem;
      margin-bottom: 6px;
      color: var(--muted);
    }

    .progress-track {
      height: 9px;
      background: var(--surface-3);
      border-radius: 999px;
      overflow: hidden;
    }

    .progress-fill {
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, var(--tg), var(--wa));
      transition: width 0.2s ease;
    }

    .stickers-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(126px, 1fr));
      gap: 12px;
      margin-top: 14px;
    }

    .sticker-item {
      background: var(--surface-2);
      border: 2px solid transparent;
      border-radius: 14px;
      padding: 10px;
      text-align: center;
      position: relative;
      cursor: pointer;
      transition: all 0.18s;
    }

    .sticker-item:hover {
      background: var(--surface-3);
    }

    .sticker-item.selected {
      border-color: var(--wa);
      background: rgba(37, 211, 102, 0.08);
    }

    .checkerboard {
      background-image:
        linear-gradient(45deg, #1b272e 25%, transparent 25%),
        linear-gradient(-45deg, #1b272e 25%, transparent 25%),
        linear-gradient(45deg, transparent 75%, #1b272e 75%),
        linear-gradient(-45deg, transparent 75%, #1b272e 75%);
      background-size: 16px 16px;
      background-position: 0 0, 0 8px, 8px -8px, -8px 0;
      border-radius: 10px;
      aspect-ratio: 1 / 1;
      display: grid;
      place-items: center;
      overflow: hidden;
      margin-bottom: 7px;
    }

    .sticker-item img {
      width: 100%;
      height: 100%;
      object-fit: contain;
    }

    .sticker-meta {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 0.72rem;
      color: var(--muted);
    }

    .tag-anim {
      background: rgba(42, 171, 238, 0.18);
      color: #67c7ff;
      padding: 1px 6px;
      border-radius: 6px;
      font-weight: 700;
    }

    .tag-static {
      background: rgba(37, 211, 102, 0.16);
      color: #65eb96;
      padding: 1px 6px;
      border-radius: 6px;
      font-weight: 700;
    }

    .del-btn {
      position: absolute;
      top: 6px;
      left: 6px;
      width: 24px;
      height: 24px;
      border-radius: 50%;
      background: rgba(11, 20, 26, 0.8);
      color: #ff8a96;
      border: 1px solid rgba(255, 255, 255, 0.12);
      font-size: 13px;
      cursor: pointer;
      display: grid;
      place-items: center;
    }

    /* WhatsApp Phone Preview */
    .wa-phone {
      border-radius: 22px;
      overflow: hidden;
      border: 1px solid var(--border);
      background: #0b141a;
      box-shadow: 0 18px 40px rgba(0, 0, 0, 0.35);
    }

    .wa-phone.light {
      background: #efeae2;
      color: #111b21;
    }

    .wa-top {
      background: #202c33;
      color: #e9edef;
      padding: 12px 15px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .wa-phone.light .wa-top {
      background: #008069;
      color: #ffffff;
    }

    .wa-chat-body {
      padding: 18px 14px;
      min-height: 290px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      background-image: radial-gradient(rgba(255, 255, 255, 0.04) 1px, transparent 0);
      background-size: 18px 18px;
    }

    .wa-phone.light .wa-chat-body {
      background-image: radial-gradient(rgba(0, 0, 0, 0.06) 1px, transparent 0);
    }

    .wa-msg {
      align-self: flex-start;
      background: #202c33;
      color: #e9edef;
      padding: 8px 12px;
      border-radius: 12px 12px 12px 2px;
      font-size: 0.82rem;
      max-width: 82%;
    }

    .wa-phone.light .wa-msg {
      background: #ffffff;
      color: #111b21;
    }

    .wa-sticker-bubble {
      align-self: flex-end;
      text-align: center;
    }

    .wa-sticker-bubble img {
      width: 168px;
      height: 168px;
      object-fit: contain;
      display: block;
    }

    .wa-time {
      font-size: 0.7rem;
      color: var(--muted);
      margin-top: 3px;
    }

    .export-panel {
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-top: 14px;
    }

    /* Direct Download Shelf for Mobile / Local / Restricted WebViews */
    .ready-files-box {
      display: none;
      margin-top: 14px;
      background: rgba(37, 211, 102, 0.08);
      border: 1px solid rgba(37, 211, 102, 0.32);
      border-radius: 14px;
      padding: 14px;
    }

    .ready-files-box.show {
      display: block;
    }

    .ready-file-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      background: var(--surface-2);
      padding: 9px 12px;
      border-radius: 10px;
      margin-top: 8px;
      flex-wrap: wrap;
    }

    .code-box {
      background: #080f14;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 14px;
      font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
      font-size: 0.78rem;
      color: #a9d6e5;
      overflow-x: auto;
      direction: ltr;
      text-align: left;
      max-height: 360px;
      white-space: pre;
    }

    .hidden {
      display: none !important;
    }
  </style>
</head>
<body>
  <header>
    <div class="header-inner">
      <div class="brand">
        <div class="brand-logo">T2W</div>
        <div>
          <h1>Tele2WA Studio — محوّل ملصقات تيليجرام إلى واتساب</h1>
          <p>تحويل فوري لحزم ZIP وملفات MP4 / WEBM / TGS / PNG إلى .wastickers جاهز للواتساب</p>
        </div>
      </div>
      <div class="badge-row">
        <span class="pill"><span class="dot"></span> 512×512 تلقائي</span>
        <span class="pill">متحرك &lt; 500 KB</span>
        <span class="pill">ثابت &lt; 100 KB</span>
      </div>
    </div>
  </header>

  <main class="container">
    <div class="tabs">
      <button class="tab-btn active" data-tab="tab-local">1. استيراد ملفات / ZIP (الأسرع)</button>
      <button class="tab-btn" data-tab="tab-telegram">2. استيراد برابط تيليجرام</button>
      <button class="tab-btn" data-tab="tab-python">3. سكربت الحاسوب (Python)</button>
    </div>

    <!-- TAB 1: LOCAL & ZIP CONVERTER -->
    <section id="tab-local">
      <div class="grid">
        <div>
          <div class="card">
            <div class="card-title">
              <span>رفع حزمة تيليجرام (ZIP) أو ملفات الملصقات مباشرة</span>
              <span style="font-size:0.78rem;color:var(--muted);" id="countBadge">0 ملصق جاهز</span>
            </div>

            <div class="dropzone" id="dropzone">
              <div class="drop-icon">📦</div>
              <h3>اسحب الملفات هنا أو اضغط لاختيارها من جهازك</h3>
              <p>يدعم ملفات <b>.zip</b> القادمة من بوتات تيليجرام، ومقاطع <b>.mp4 / .webm / .mov / .gif</b>، وملصقات <b>.tgs / .webp / .png</b></p>
              <div class="btn-row">
                <button type="button" class="btn btn-primary" id="pickFilesBtn">اختيار ملفات أو ZIP</button>
                <button type="button" class="btn btn-danger hidden" id="clearAllBtn">مسح الكل</button>
              </div>
              <input type="file" id="fileInput" multiple accept="*/*" class="hidden" />
            </div>

            <!-- 0-Byte Telegram Cloud Warning -->
            <div class="alert-box alert-warn" id="zeroByteAlert">
              <b>⚠️ تنبيه: تم اختيار ملف سحابي غير محمّل بعد (حجمه 0 بايت)!</b><br />
              تطبيق تيليجرام يعرض أحياناً الملفات قبل تنزيلها لذاكرة الهاتف. لحل المشكلة:<br />
              1. افتح تيليجرام واضغط على النقاط الثلاث (⋮) بجانب الملف المضغوط أو الفيديو.<br />
              2. اختر <b>حفظ في التنزيلات (Save to Downloads)</b>.<br />
              3. ارجع هنا واضغط <b>اختيار ملفات أو ZIP</b> واختره من مجلد <b>التنزيلات (Downloads)</b>.
            </div>

            <!-- Generic Error Alert -->
            <div class="alert-box alert-error" id="errorAlert"></div>

            <!-- Live Pack Content Inspector -->
            <div class="inspector-bar" id="inspectorBar">
              <div style="font-weight:700;color:var(--wa);">🔍 فاحص محتويات الملف (البصمة الرقمية الداخلية):</div>
              <div class="inspector-chips" id="inspectorChips"></div>
            </div>

            <!-- Progress Bar -->
            <div class="progress-wrap" id="progressWrap">
              <div class="progress-head">
                <span id="progressLabel">جاري المعالجة...</span>
                <span id="progressPercent">0%</span>
              </div>
              <div class="progress-track">
                <div class="progress-fill" id="progressFill"></div>
              </div>
            </div>
          </div>

          <div class="card">
            <div class="card-title">
              <span>إعدادات الحزمة والمعالجة</span>
            </div>
            <div class="controls-grid">
              <div class="field">
                <label>اسم حزمة الملصقات</label>
                <input type="text" id="packTitle" value="ملصقات تيليجرام" placeholder="اكتب اسم الحزمة..." />
              </div>
              <div class="field">
                <label>اسم المصمم / الحقوق</label>
                <input type="text" id="packAuthor" value="GIF.S" placeholder="اسمك أو قناتك..." />
              </div>
              <div class="field">
                <label>هامش الأمان حول الملصق</label>
                <select id="paddingSelect">
                  <option value="0.04" selected>خفيف (4% - موصى به)</option>
                  <option value="0">بدون هامش (0%)</option>
                  <option value="0.10">متوسط (10%)</option>
                  <option value="0.16">واسع (16%)</option>
                </select>
              </div>
              <div class="field">
                <label>تفريغ الخلفية التلقائي</label>
                <select id="bgRemoveSelect">
                  <option value="none" selected>إبقاء الخلفية / الشفافية الأصلية</option>
                  <option value="black">إزالة الخلفية السوداء</option>
                  <option value="green">إزالة الخلفية الخضراء (كروما)</option>
                </select>
              </div>
            </div>

            <div class="toggle-row">
              <label class="toggle-chip">
                <input type="checkbox" id="whiteBorderCheck" />
                <span>إضافة إطار أبيض للملصقات الثابتة</span>
              </label>
              <label class="toggle-chip">
                <input type="checkbox" id="splitTypeCheck" checked />
                <span>فصل المتحرك عن الثابت تلقائياً (شرط واتساب)</span>
              </label>
            </div>
          </div>

          <!-- Converted Stickers Grid -->
          <div class="card" id="stickersCard">
            <div class="card-title">
              <span>الملصقات الجاهزة (<span id="readyCounter">0</span>)</span>
              <span style="font-size:0.78rem;color:var(--muted);">اضغط على أي ملصق لمعاينته في واتساب</span>
            </div>
            <div id="emptyState" style="text-align:center;padding:28px 10px;color:var(--muted);font-size:0.88rem;">
              لم يتم استيراد أي ملصقات بعد. اختر ملف ZIP أو مقاطع MP4 من الأعلى للبدء فوراً.
            </div>
            <div class="stickers-grid" id="stickersGrid"></div>
          </div>
        </div>

        <!-- RIGHT COLUMN: LIVE WHATSAPP PREVIEW & EXPORT -->
        <div>
          <div class="card">
            <div class="card-title">
              <span>معاينة حية داخل واتساب</span>
              <button type="button" class="btn btn-secondary" style="padding:5px 10px;font-size:0.76rem;" id="toggleThemeBtn">تبديل نهاري / ليلي</button>
            </div>

            <div class="wa-phone" id="waPhone">
              <div class="wa-top">
                <div style="display:flex;align-items:center;gap:10px;">
                  <div style="width:34px;height:34px;border-radius:50%;background:var(--wa);color:#062011;display:grid;place-items:center;font-weight:800;">G</div>
                  <div>
                    <div style="font-size:0.88rem;font-weight:700;" id="previewPackHeader">ملصقات تيليجرام</div>
                    <div style="font-size:0.7rem;opacity:0.8;">متصل الآن • معاينة الحجم والشكل</div>
                  </div>
                </div>
                <span style="font-size:0.75rem;opacity:0.85;" id="previewSizeBadge">-- KB</span>
              </div>

              <div class="wa-chat-body">
                <div class="wa-msg">شلون يطلع الملصق بالمحادثة؟ 👀</div>
                <div class="wa-sticker-bubble">
                  <img id="previewStickerImg" alt="معاينة الملصق" src="data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><rect width='200' height='200' rx='24' fill='%231f2c34'/><text x='50%' y='50%' dominant-baseline='middle' text-anchor='middle' fill='%238696a0' font-family='sans-serif' font-size='14'>اختر ملصقاً للمعاينة</text></svg>" />
                  <div class="wa-time" id="previewStatusText">512×512 WebP • جاهز</div>
                </div>
              </div>
            </div>

            <div class="export-panel">
              <button type="button" class="btn btn-primary" id="exportWastickersBtn" disabled>
                📥 تحميل حزمة .wastickers جاهزة للواتساب
              </button>
              <button type="button" class="btn btn-secondary" id="downloadSingleBtn" disabled>
                🖼️ تحميل الملصق المحدد فقط (.webp)
              </button>
              <button type="button" class="btn btn-secondary" id="exportZipWebpBtn" disabled>
                🗂️ تحميل جميع الملصقات كملف ZIP
              </button>
            </div>

            <!-- Direct Download / Share Box (Works even before uploading to GitHub) -->
            <div class="ready-files-box" id="readyFilesBox">
              <div style="font-size:0.85rem;font-weight:800;color:var(--wa);">✅ الملفات الجاهزة للحفظ أو المشاركة الفورية:</div>
              <div style="font-size:0.76rem;color:var(--muted);margin-top:2px;">
                إذا لم يبدأ التنزيل التلقائي بسبب فتح الملف محلياً قبل رفعه على GitHub، اضغط <b>مشاركة / فتح</b> أو اضغط مطولاً على <b>تنزيل مباشر</b>:
              </div>
              <div id="readyFilesList"></div>
            </div>

            <div style="margin-top:14px;background:var(--surface-2);border-radius:12px;padding:12px;font-size:0.8rem;color:var(--muted);">
              <b style="color:var(--text);">طريقة الإضافة للواتساب على الموبايل:</b><br />
              بعد حفظ ملف <b>.wastickers</b>، اضغط عليه واختر الفتح بواسطة تطبيق <b>Sticker Maker</b> ليتم استيراد الحزمة بالكامل إلى واتساب بنقرة واحدة.
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- TAB 2: TELEGRAM LINK / BOT TOKEN -->
    <section id="tab-telegram" class="hidden">
      <div class="card" style="max-width:740px;margin:0 auto;">
        <div class="card-title">
          <span>استيراد حزمة مباشرة عبر رابط تيليجرام وتوكن البوت</span>
        </div>
        <p style="font-size:0.85rem;color:var(--muted);margin-bottom:14px;">
          أدخل رابط حزمة الملصقات (مثل <code>https://t.me/addstickers/Animals</code>) مع توكن أي بوت من <code>@BotFather</code> لجلب الملصقات وتحويلها مباشرة.
        </p>
        <div class="controls-grid">
          <div class="field">
            <label>رابط الحزمة أو اسمها المختصر</label>
            <input type="text" id="tgPackInput" placeholder="https://t.me/addstickers/..." />
          </div>
          <div class="field">
            <label>توكن البوت (Bot Token)</label>
            <input type="text" id="tgTokenInput" placeholder="123456789:ABCdefGHIjklMNO..." />
          </div>
        </div>
        <div style="margin-top:14px;display:flex;gap:10px;flex-wrap:wrap;">
          <button type="button" class="btn btn-primary" id="fetchTgBtn">جلب وتحويل الحزمة الآن</button>
        </div>
        <div class="alert-box alert-warn" id="tgCorsAlert" style="margin-top:14px;"></div>
      </div>
    </section>

    <!-- TAB 3: PYTHON SCRIPT -->
    <section id="tab-python" class="hidden">
      <div class="card" style="max-width:860px;margin:0 auto;">
        <div class="card-title">
          <span>سكربت البايثون للحاسوب (تحويل مجلد فيديوهات MP4 دفعة واحدة)</span>
          <button type="button" class="btn btn-primary" id="copyPyBtn">نسخ الكود</button>
        </div>
        <p style="font-size:0.85rem;color:var(--muted);margin-bottom:12px;">
          احفظ الكود باسم <code>convert.py</code> بجانب مجلد <code>فيديوهات_MP4</code> وشغّله لتحويل عشرات الفيديوهات تلقائياً إلى <code>.wastickers</code>.
        </p>
        <div class="code-box" id="pythonCodeBox">import math, os, subprocess, zipfile, imageio_ffmpeg

PACK_TITLE = "ملصقات متحركة"
AUTHOR_NAME = "GIF.S"
REMOVE_BLACK_BG = False
REMOVE_GREEN_BG = False

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, "فيديوهات_MP4")
OUTPUT_DIR = os.path.join(BASE_DIR, "جاهز_للواتس")
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
EXTS = (".mp4", ".webm", ".mov", ".mkv", ".gif")

def convert_video(src, dst):
    vf = []
    if REMOVE_BLACK_BG: vf.append("colorkey=0x000000:0.12:0.10")
    if REMOVE_GREEN_BG: vf.append("colorkey=0x00FF00:0.22:0.12")
    for fps, q in [(20,75), (16,65), (14,50), (12,38), (10,25), (8,20)]:
        chain = ",".join(vf + [f"scale=512:512:force_original_aspect_ratio=decrease,pad=512:512:(ow-iw)/2:(oh-ih)/2:color=0x00000000,fps={fps}"])
        subprocess.run([FFMPEG, "-y", "-i", src, "-t", "8", "-vf", chain, "-vcodec", "libwebp", "-q:v", str(q), "-loop", "0", "-an", dst], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if os.path.exists(dst) and os.path.getsize(dst) <= 485 * 1024:
            return True
    return os.path.exists(dst)

videos = sorted([f for f in os.listdir(INPUT_DIR) if f.lower().endswith(EXTS)])
webps = []
for idx, v in enumerate(videos, 1):
    out = os.path.join(OUTPUT_DIR, f"{idx:03d}.webp")
    if convert_video(os.path.join(INPUT_DIR, v), out):
        webps.append(out)

if webps:
    tray = os.path.join(OUTPUT_DIR, "tray.png")
    subprocess.run([FFMPEG, "-y", "-i", os.path.join(INPUT_DIR, videos[0]), "-vframes", "1", "-vf", "scale=96:96:force_original_aspect_ratio=decrease,pad=96:96:(ow-iw)/2:(oh-ih)/2:color=0x00000000", tray], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for p in range(math.ceil(len(webps) / 30)):
        chunk = webps[p*30:(p+1)*30]
        while len(chunk) < 3: chunk.append(chunk[-1])
        with zipfile.ZipFile(os.path.join(OUTPUT_DIR, f"{PACK_TITLE}_{p+1}.wastickers"), "w", zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("title.txt", PACK_TITLE.encode("utf-8"))
            zf.writestr("author.txt", AUTHOR_NAME.encode("utf-8"))
            if os.path.exists(tray): zf.write(tray, "tray.png")
            for i, w in enumerate(chunk, 1): zf.write(w, f"{i}.webp")
    print("Done!")</div>
      </div>
    </section>
  </main>

  <script>
    // ================= STATE =================
    const stickers = []; // { id, name, blob, url, sizeKB, isAnimated }
    let selectedStickerId = null;

    // ================= DOM ELEMENTS =================
    const dropzone = document.getElementById('dropzone');
    const fileInput = document.getElementById('fileInput');
    const pickFilesBtn = document.getElementById('pickFilesBtn');
    const clearAllBtn = document.getElementById('clearAllBtn');
    const zeroByteAlert = document.getElementById('zeroByteAlert');
    const errorAlert = document.getElementById('errorAlert');
    const inspectorBar = document.getElementById('inspectorBar');
    const inspectorChips = document.getElementById('inspectorChips');
    const progressWrap = document.getElementById('progressWrap');
    const progressLabel = document.getElementById('progressLabel');
    const progressPercent = document.getElementById('progressPercent');
    const progressFill = document.getElementById('progressFill');
    const stickersGrid = document.getElementById('stickersGrid');
    const emptyState = document.getElementById('emptyState');
    const countBadge = document.getElementById('countBadge');
    const readyCounter = document.getElementById('readyCounter');
    const exportWastickersBtn = document.getElementById('exportWastickersBtn');
    const downloadSingleBtn = document.getElementById('downloadSingleBtn');
    const exportZipWebpBtn = document.getElementById('exportZipWebpBtn');
    const previewStickerImg = document.getElementById('previewStickerImg');
    const previewSizeBadge = document.getElementById('previewSizeBadge');
    const previewStatusText = document.getElementById('previewStatusText');
    const previewPackHeader = document.getElementById('previewPackHeader');
    const packTitleInput = document.getElementById('packTitle');
    const packAuthorInput = document.getElementById('packAuthor');
    const readyFilesBox = document.getElementById('readyFilesBox');
    const readyFilesList = document.getElementById('readyFilesList');

    // ================= TABS =================
    document.querySelectorAll('.tab-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        ['tab-local', 'tab-telegram', 'tab-python'].forEach(id => {
          document.getElementById(id).classList.toggle('hidden', id !== btn.dataset.tab);
        });
      });
    });

    packTitleInput.addEventListener('input', () => {
      previewPackHeader.textContent = packTitleInput.value.trim() || 'ملصقات تيليجرام';
    });

    document.getElementById('toggleThemeBtn').addEventListener('click', () => {
      document.getElementById('waPhone').classList.toggle('light');
    });

    // ================= MAGIC BYTES DETECTOR =================
    function detectMagicType(uint8, filename = '') {
      const lower = filename.toLowerCase();
      if (uint8.length >= 4) {
        if (uint8[0] === 0x50 && uint8[1] === 0x4B && uint8[2] === 0x03 && uint8[3] === 0x04) return 'zip';
        if (uint8[0] === 0x89 && uint8[1] === 0x50 && uint8[2] === 0x4E && uint8[3] === 0x47) return 'png';
        if (uint8[0] === 0xFF && uint8[1] === 0xD8 && uint8[2] === 0xFF) return 'jpg';
        if (uint8[0] === 0x47 && uint8[1] === 0x49 && uint8[2] === 0x46 && uint8[3] === 0x38) return 'gif';
        if (uint8[0] === 0x1A && uint8[1] === 0x45 && uint8[2] === 0xDF && uint8[3] === 0xA3) return 'webm';
        if (uint8[0] === 0x1F && uint8[1] === 0x8B) return 'tgs';
      }
      if (
        uint8.length >= 12 &&
        uint8[0] === 0x52 && uint8[1] === 0x49 && uint8[2] === 0x46 && uint8[3] === 0x46 &&
        uint8[8] === 0x57 && uint8[9] === 0x45 && uint8[10] === 0x42 && uint8[11] === 0x50
      ) {
        return 'webp';
      }
      if (
        uint8.length >= 8 &&
        uint8[4] === 0x66 && uint8[5] === 0x74 && uint8[6] === 0x79 && uint8[7] === 0x70
      ) {
        return 'mp4';
      }

      if (lower.endsWith('.zip') || lower.endsWith('.wastickers')) return 'zip';
      if (lower.endsWith('.mp4') || lower.endsWith('.mov') || lower.endsWith('.m4v')) return 'mp4';
      if (lower.endsWith('.webm') || lower.endsWith('.mkv')) return 'webm';
      if (lower.endsWith('.tgs')) return 'tgs';
      if (lower.endsWith('.webp')) return 'webp';
      if (lower.endsWith('.png')) return 'png';
      if (lower.endsWith('.jpg') || lower.endsWith('.jpeg')) return 'jpg';
      if (lower.endsWith('.gif')) return 'gif';
      return 'unknown';
    }

    // ================= RIFF ANIMATED WEBP MUXER =================
    function writeUint24LE(arr, val) {
      arr.push(val & 0xff, (val >> 8) & 0xff, (val >> 16) & 0xff);
    }

    function writeUint32LE(arr, val) {
      arr.push(val & 0xff, (val >> 8) & 0xff, (val >> 16) & 0xff, (val >>> 24) & 0xff);
    }

    function buildAnimatedWebP(frameBuffers, durationMs = 75, width = 512, height = 512) {
      const anmfBytes = [];

      for (const buf of frameBuffers) {
        const u8 = new Uint8Array(buf);
        if (u8.length < 12) continue;
        let pos = 12;
        const payload = [];

        while (pos + 8 <= u8.length) {
          const fourcc = String.fromCharCode(u8[pos], u8[pos + 1], u8[pos + 2], u8[pos + 3]);
          const csize = u8[pos + 4] | (u8[pos + 5] << 8) | (u8[pos + 6] << 16) | (u8[pos + 7] << 24);
          const padded = csize + (csize % 2);
          if (pos + 8 + padded > u8.length) break;

          if (fourcc === 'ALPH' || fourcc === 'VP8 ' || fourcc === 'VP8L') {
            payload.push(u8[pos], u8[pos + 1], u8[pos + 2], u8[pos + 3]);
            writeUint32LE(payload, csize);
            for (let i = 0; i < padded; i++) {
              payload.push(u8[pos + 8 + i]);
            }
          }
          pos += 8 + padded;
        }

        if (payload.length === 0) continue;

        const anmfSize = 16 + payload.length;
        anmfBytes.push(0x41, 0x4E, 0x4D, 0x46);
        writeUint32LE(anmfBytes, anmfSize);
        anmfBytes.push(0, 0, 0, 0, 0, 0);
        writeUint24LE(anmfBytes, width - 1);
        writeUint24LE(anmfBytes, height - 1);
        writeUint24LE(anmfBytes, durationMs);
        anmfBytes.push(0x03);
        for (let i = 0; i < payload.length; i++) anmfBytes.push(payload[i]);
      }

      const vp8x = [0x56, 0x50, 0x38, 0x58];
      writeUint32LE(vp8x, 10);
      vp8x.push(0x12, 0, 0, 0);
      writeUint24LE(vp8x, width - 1);
      writeUint24LE(vp8x, height - 1);

      const anim = [0x41, 0x4E, 0x49, 0x4D];
      writeUint32LE(anim, 6);
      anim.push(0, 0, 0, 0, 0, 0);

      const bodyLen = 4 + vp8x.length + anim.length + anmfBytes.length;
      const out = new Uint8Array(8 + bodyLen);
      out.set([0x52, 0x49, 0x46, 0x46], 0);
      out[4] = bodyLen & 0xff;
      out[5] = (bodyLen >> 8) & 0xff;
      out[6] = (bodyLen >> 16) & 0xff;
      out[7] = (bodyLen >>> 24) & 0xff;
      out.set([0x57, 0x45, 0x42, 0x50], 8);

      let offset = 12;
      out.set(vp8x, offset); offset += vp8x.length;
      out.set(anim, offset); offset += anim.length;
      out.set(anmfBytes, offset);

      return new Blob([out], { type: 'image/webp' });
    }

    // ================= CANVAS PROCESSING HELPERS =================
    function applyChromaKey(ctx, mode) {
      if (mode === 'none') return;
      const imgData = ctx.getImageData(0, 0, 512, 512);
      const d = imgData.data;
      for (let i = 0; i < d.length; i += 4) {
        const r = d[i], g = d[i + 1], b = d[i + 2];
        if (mode === 'black') {
          const maxC = Math.max(r, g, b);
          if (maxC < 26) {
            d[i + 3] = 0;
          } else if (maxC < 48) {
            d[i + 3] = Math.round(((maxC - 26) / 22) * d[i + 3]);
          }
        } else if (mode === 'green') {
          if (g > 110 && g > r * 1.35 && g > b * 1.35) {
            d[i + 3] = 0;
          }
        }
      }
      ctx.putImageData(imgData, 0, 0);
    }

    function canvasToWebPBuffer(canvas, quality) {
      return new Promise(resolve => {
        canvas.toBlob(async blob => {
          if (!blob) return resolve(null);
          resolve(await blob.arrayBuffer());
        }, 'image/webp', quality);
      });
    }

    // ================= STATIC IMAGE CONVERTER (< 100 KB) =================
    async function convertStaticImageToWebP(blob, name) {
      const url = URL.createObjectURL(blob);
      const img = await new Promise((resolve, reject) => {
        const el = new Image();
        el.onload = () => resolve(el);
        el.onerror = reject;
        el.src = url;
      });
      URL.revokeObjectURL(url);

      const padRatio = parseFloat(document.getElementById('paddingSelect').value || '0.04');
      const bgMode = document.getElementById('bgRemoveSelect').value;
      const addBorder = document.getElementById('whiteBorderCheck').checked;

      const canvas = document.createElement('canvas');
      canvas.width = 512;
      canvas.height = 512;
      const ctx = canvas.getContext('2d', { willReadFrequently: true });

      const usable = 512 * (1 - padRatio * 2);
      const scale = Math.min(usable / img.width, usable / img.height);
      const dw = img.width * scale;
      const dh = img.height * scale;
      const dx = (512 - dw) / 2;
      const dy = (512 - dh) / 2;

      if (addBorder) {
        const off = document.createElement('canvas');
        off.width = 512;
        off.height = 512;
        const octx = off.getContext('2d');
        octx.drawImage(img, dx, dy, dw, dh);
        applyChromaKey(octx, bgMode);

        const sil = document.createElement('canvas');
        sil.width = 512;
        sil.height = 512;
        const sctx = sil.getContext('2d');
        sctx.drawImage(off, 0, 0);
        sctx.globalCompositeOperation = 'source-in';
        sctx.fillStyle = '#ffffff';
        sctx.fillRect(0, 0, 512, 512);

        const radius = 8;
        for (let a = 0; a < Math.PI * 2; a += Math.PI / 8) {
          ctx.drawImage(sil, Math.cos(a) * radius, Math.sin(a) * radius);
        }
        ctx.drawImage(off, 0, 0);
      } else {
        ctx.drawImage(img, dx, dy, dw, dh);
        applyChromaKey(ctx, bgMode);
      }

      let finalBlob = null;
      for (const q of [0.90, 0.80, 0.70, 0.58, 0.45, 0.32]) {
        const b = await new Promise(res => canvas.toBlob(res, 'image/webp', q));
        finalBlob = b;
        if (b && b.size <= 96 * 1024) break;
      }

      return {
        blob: finalBlob,
        sizeKB: +(finalBlob.size / 1024).toFixed(1),
        isAnimated: false,
        name
      };
    }

    // ================= VIDEO (MP4 / WEBM / MOV / GIF) CONVERTER (< 500 KB) =================
    async function convertVideoToAnimatedWebP(blob, mimeType, name) {
      const videoBlob = new Blob([blob], { type: mimeType || 'video/mp4' });
      const url = URL.createObjectURL(videoBlob);
      const video = document.createElement('video');
      video.muted = true;
      video.playsInline = true;
      video.preload = 'auto';
      video.src = url;

      await new Promise((resolve, reject) => {
        video.onloadedmetadata = () => resolve();
        video.onerror = () => reject(new Error('تعذر قراءة الفيديو'));
      });

      const rawDur = (isFinite(video.duration) && video.duration > 0) ? video.duration : 3.0;
      const duration = Math.min(rawDur, 6.0);
      const padRatio = parseFloat(document.getElementById('paddingSelect').value || '0.04');
      const bgMode = document.getElementById('bgRemoveSelect').value;

      const canvas = document.createElement('canvas');
      canvas.width = 512;
      canvas.height = 512;
      const ctx = canvas.getContext('2d', { willReadFrequently: true });

      const usable = 512 * (1 - padRatio * 2);
      const vw = video.videoWidth || 512;
      const vh = video.videoHeight || 512;
      const scale = Math.min(usable / vw, usable / vh);
      const dw = vw * scale;
      const dh = vh * scale;
      const dx = (512 - dw) / 2;
      const dy = (512 - dh) / 2;

      const attempts = [
        { fps: 14, quality: 0.72 },
        { fps: 11, quality: 0.56 },
        { fps: 9,  quality: 0.42 },
        { fps: 7,  quality: 0.30 }
      ];

      let resultBlob = null;

      for (const cfg of attempts) {
        const totalFrames = Math.max(4, Math.min(48, Math.round(duration * cfg.fps)));
        const stepSec = duration / totalFrames;
        const durationMs = Math.max(45, Math.round(1000 / cfg.fps));
        const frameBuffers = [];

        for (let i = 0; i < totalFrames; i++) {
          const t = Math.min(duration - 0.02, i * stepSec);
          await new Promise(resolve => {
            let done = false;
            const finish = () => { if (!done) { done = true; resolve(); } };
            video.onseeked = finish;
            video.currentTime = Math.max(0, t);
            setTimeout(finish, 260);
          });

          ctx.clearRect(0, 0, 512, 512);
          ctx.drawImage(video, dx, dy, dw, dh);
          applyChromaKey(ctx, bgMode);

          const fb = await canvasToWebPBuffer(canvas, cfg.quality);
          if (fb) frameBuffers.push(fb);
        }

        if (frameBuffers.length >= 2) {
          resultBlob = buildAnimatedWebP(frameBuffers, durationMs, 512, 512);
          if (resultBlob.size <= 485 * 1024) break;
        }
      }

      URL.revokeObjectURL(url);

      if (!resultBlob || resultBlob.size === 0) {
        throw new Error('فشل ترميز الفيديو إلى ملصق متحرك');
      }

      return {
        blob: resultBlob,
        sizeKB: +(resultBlob.size / 1024).toFixed(1),
        isAnimated: true,
        name
      };
    }

    // ================= TGS (LOTTIE GZIP) CONVERTER (< 500 KB) =================
    async function convertTgsToAnimatedWebP(blob, name) {
      if (typeof DecompressionStream === 'undefined' || typeof lottie === 'undefined') {
        throw new Error('المتصفح لا يدعم فك ضغط TGS مباشرة');
      }
      const ds = new DecompressionStream('gzip');
      const decompressedStream = blob.stream().pipeThrough(ds);
      const jsonText = await new Response(decompressedStream).text();
      const animData = JSON.parse(jsonText);

      const container = document.createElement('div');
      container.style.cssText = 'position:fixed;left:-9999px;top:-9999px;width:512px;height:512px;';
      document.body.appendChild(container);

      const anim = lottie.loadAnimation({
        container,
        renderer: 'canvas',
        loop: false,
        autoplay: false,
        animationData: animData
      });

      await new Promise(res => {
        if (anim.isLoaded) res();
        else anim.addEventListener('DOMLoaded', res);
      });

      const totalRawFrames = anim.totalFrames || 30;
      const srcFps = anim.frameRate || 30;
      const durationSec = Math.min(totalRawFrames / srcFps, 5.0);

      let resultBlob = null;
      for (const cfg of [{ fps: 15, q: 0.75 }, { fps: 11, q: 0.52 }, { fps: 8, q: 0.35 }]) {
        const count = Math.max(4, Math.min(45, Math.round(durationSec * cfg.fps)));
        const durationMs = Math.round(1000 / cfg.fps);
        const frameBuffers = [];
        const lottieCanvas = container.querySelector('canvas');

        for (let i = 0; i < count; i++) {
          const targetFrame = Math.min(totalRawFrames - 1, Math.round((i / count) * totalRawFrames));
          anim.goToAndStop(targetFrame, true);
          if (lottieCanvas) {
            const fb = await canvasToWebPBuffer(lottieCanvas, cfg.q);
            if (fb) frameBuffers.push(fb);
          }
        }

        if (frameBuffers.length >= 2) {
          resultBlob = buildAnimatedWebP(frameBuffers, durationMs, 512, 512);
          if (resultBlob.size <= 485 * 1024) break;
        }
      }

      anim.destroy();
      container.remove();

      return {
        blob: resultBlob,
        sizeKB: +(resultBlob.size / 1024).toFixed(1),
        isAnimated: true,
        name
      };
    }

    // ================= INGESTION PIPELINE =================
    async function handleIncomingFiles(fileList) {
      zeroByteAlert.classList.remove('show');
      errorAlert.classList.remove('show');

      const files = Array.from(fileList || []);
      if (!files.length) return;

      if (files.some(f => f.size === 0)) {
        zeroByteAlert.classList.add('show');
      }

      const validInputFiles = files.filter(f => f.size > 0);
      if (!validInputFiles.length) return;

      const queue = [];
      const stats = { mp4: 0, webm: 0, tgs: 0, webp: 0, png: 0, jpg: 0, gif: 0, skipped: 0 };

      for (const file of validInputFiles) {
        const headBuf = await file.slice(0, 16).arrayBuffer();
        const kind = detectMagicType(new Uint8Array(headBuf), file.name);

        if (kind === 'zip') {
          if (typeof JSZip === 'undefined') {
            showError('مكتبة فك الضغط JSZip لم تُحمّل بعد، تأكد من اتصال الإنترنت ثم أعد المحاولة.');
            return;
          }
          try {
            const zip = await JSZip.loadAsync(file);
            const entries = Object.values(zip.files).filter(entry => {
              if (entry.dir) return false;
              const p = entry.name;
              if (p.includes('__MACOSX') || p.split('/').pop().startsWith('.')) return false;
              return true;
            });

            entries.sort((a, b) => a.name.localeCompare(b.name, undefined, { numeric: true }));

            for (const entry of entries) {
              const rawBlob = await entry.async('blob');
              if (rawBlob.size === 0) continue;
              const eHead = new Uint8Array(await rawBlob.slice(0, 16).arrayBuffer());
              const eType = detectMagicType(eHead, entry.name);
              const baseName = entry.name.split('/').pop();

              if (['mp4', 'webm', 'tgs', 'webp', 'png', 'jpg', 'gif'].includes(eType)) {
                stats[eType]++;
                queue.push({ name: baseName, blob: rawBlob, type: eType });
              } else {
                stats.skipped++;
              }
            }
          } catch (err) {
            showError('تعذر فتح الملف المضغوط: ' + err.message);
          }
        } else if (['mp4', 'webm', 'tgs', 'webp', 'png', 'jpg', 'gif'].includes(kind)) {
          stats[kind]++;
          queue.push({ name: file.name, blob: file, type: kind });
        } else {
          stats.skipped++;
        }
      }

      inspectorChips.innerHTML = '';
      const labels = {
        mp4: 'فيديو MP4',
        webm: 'ملصق WEBM',
        tgs: 'متحرك TGS',
        webp: 'صورة WEBP',
        png: 'صورة PNG',
        jpg: 'صورة JPG',
        gif: 'متحرك GIF'
      };
      Object.entries(labels).forEach(([k, label]) => {
        if (stats[k] > 0) {
          const span = document.createElement('span');
          span.className = 'chip';
          span.textContent = `${label}: ${stats[k]}`;
          inspectorChips.appendChild(span);
        }
      });
      if (stats.skipped > 0) {
        const span = document.createElement('span');
        span.className = 'chip';
        span.style.color = 'var(--muted)';
        span.textContent = `ملفات تعريفية متجاهلة: ${stats.skipped}`;
        inspectorChips.appendChild(span);
      }
      if (inspectorChips.children.length > 0) {
        inspectorBar.classList.add('show');
      }

      if (queue.length === 0) {
        showError('لم يتم العثور على ملفات وسائط صالحة (MP4 / WEBM / TGS / WEBP / PNG) داخل الملف المختار.');
        return;
      }

      progressWrap.classList.add('show');
      for (let i = 0; i < queue.length; i++) {
        const item = queue[i];
        const pct = Math.round(((i) / queue.length) * 100);
        progressLabel.textContent = `جاري تحويل (${i + 1}/${queue.length}): ${item.name}`;
        progressPercent.textContent = pct + '%';
        progressFill.style.width = pct + '%';

        try {
          let converted = null;
          if (item.type === 'mp4') {
            converted = await convertVideoToAnimatedWebP(item.blob, 'video/mp4', item.name);
          } else if (item.type === 'webm') {
            converted = await convertVideoToAnimatedWebP(item.blob, 'video/webm', item.name);
          } else if (item.type === 'gif') {
            converted = await convertVideoToAnimatedWebP(item.blob, 'image/gif', item.name);
          } else if (item.type === 'tgs') {
            converted = await convertTgsToAnimatedWebP(item.blob, item.name);
          } else if (item.type === 'webp') {
            const bytes = new Uint8Array(await item.blob.slice(0, 64).arrayBuffer());
            const headerStr = String.fromCharCode(...bytes);
            if (headerStr.includes('ANIM') && item.blob.size <= 495 * 1024) {
              converted = {
                blob: new Blob([item.blob], { type: 'image/webp' }),
                sizeKB: +(item.blob.size / 1024).toFixed(1),
                isAnimated: true,
                name: item.name
              };
            } else {
              converted = await convertStaticImageToWebP(item.blob, item.name);
            }
          } else {
            converted = await convertStaticImageToWebP(item.blob, item.name);
          }

          if (converted && converted.blob) {
            const id = 'stk_' + Date.now() + '_' + Math.random().toString(36).slice(2, 7);
            const url = URL.createObjectURL(converted.blob);
            stickers.push({ id, ...converted, url });
            if (!selectedStickerId) selectSticker(id);
            renderStickers();
          }
        } catch (err) {
          console.warn('Skipped item:', item.name, err);
        }
      }

      progressLabel.textContent = 'اكتمل التحويل بنجاح!';
      progressPercent.textContent = '100%';
      progressFill.style.width = '100%';
      setTimeout(() => progressWrap.classList.remove('show'), 1800);
      renderStickers();
    }

    function showError(msg) {
      errorAlert.textContent = '❌ ' + msg;
      errorAlert.classList.add('show');
    }

    // ================= RENDER & PREVIEW =================
    function renderStickers() {
      countBadge.textContent = `${stickers.length} ملصق جاهز`;
      readyCounter.textContent = stickers.length;
      emptyState.classList.toggle('hidden', stickers.length > 0);
      clearAllBtn.classList.toggle('hidden', stickers.length === 0);

      const hasStickers = stickers.length > 0;
      exportWastickersBtn.disabled = !hasStickers;
      exportZipWebpBtn.disabled = !hasStickers;
      downloadSingleBtn.disabled = !selectedStickerId;

      stickersGrid.innerHTML = '';
      stickers.forEach(stk => {
        const div = document.createElement('div');
        div.className = 'sticker-item' + (stk.id === selectedStickerId ? ' selected' : '');
        div.innerHTML = `
          <button type="button" class="del-btn" title="حذف">×</button>
          <div class="checkerboard">
            <img src="${stk.url}" alt="${stk.name}" loading="lazy" />
          </div>
          <div class="sticker-meta">
            <span class="${stk.isAnimated ? 'tag-anim' : 'tag-static'}">${stk.isAnimated ? 'متحرك' : 'ثابت'}</span>
            <span>${stk.sizeKB} KB</span>
          </div>
        `;
        div.querySelector('.del-btn').addEventListener('click', e => {
          e.stopPropagation();
          removeSticker(stk.id);
        });
        div.addEventListener('click', () => selectSticker(stk.id));
        stickersGrid.appendChild(div);
      });
    }

    function selectSticker(id) {
      selectedStickerId = id;
      const stk = stickers.find(s => s.id === id);
      if (stk) {
        previewStickerImg.src = stk.url;
        previewSizeBadge.textContent = `${stk.sizeKB} KB`;
        previewStatusText.textContent = `512×512 ${stk.isAnimated ? 'Animated WebP' : 'WebP'} • مطابق لشروط واتساب`;
      }
      renderStickers();
    }

    function removeSticker(id) {
      const idx = stickers.findIndex(s => s.id === id);
      if (idx !== -1) {
        URL.revokeObjectURL(stickers[idx].url);
        stickers.splice(idx, 1);
      }
      if (selectedStickerId === id) {
        selectedStickerId = stickers[0] ? stickers[0].id : null;
        if (selectedStickerId) selectSticker(selectedStickerId);
      }
      renderStickers();
    }

    clearAllBtn.addEventListener('click', () => {
      stickers.forEach(s => URL.revokeObjectURL(s.url));
      stickers.length = 0;
      selectedStickerId = null;
      inspectorBar.classList.remove('show');
      readyFilesBox.classList.remove('show');
      readyFilesList.innerHTML = '';
      renderStickers();
    });

    // ================= TRAY ICON (96x96 PNG) =================
    async function createTrayPngBlob(stickerUrl) {
      const img = await new Promise((resolve, reject) => {
        const el = new Image();
        el.onload = () => resolve(el);
        el.onerror = reject;
        el.src = stickerUrl;
      });
      const c = document.createElement('canvas');
      c.width = 96;
      c.height = 96;
      const ctx = c.getContext('2d');
      ctx.drawImage(img, 6, 6, 84, 84);
      return await new Promise(res => c.toBlob(res, 'image/png'));
    }

    function blobToDataURL(blob) {
      return new Promise(resolve => {
        const reader = new FileReader();
        reader.onloadend = () => resolve(reader.result);
        reader.readAsDataURL(blob);
      });
    }

    // ================= UNIVERSAL DOWNLOAD + MOBILE SHARE FALLBACK =================
    async function deliverGeneratedFile(blob, filename) {
      const sizeKB = (blob.size / 1024).toFixed(1);
      const blobUrl = URL.createObjectURL(blob);
      const dataUrl = await blobToDataURL(blob);

      readyFilesBox.classList.add('show');
      const row = document.createElement('div');
      row.className = 'ready-file-row';

      const info = document.createElement('div');
      info.innerHTML = `<div style="font-size:0.82rem;font-weight:700;direction:ltr;text-align:right;">${filename}</div><div style="font-size:0.72rem;color:var(--muted);">${sizeKB} KB</div>`;

      const actions = document.createElement('div');
      actions.style.cssText = 'display:flex;gap:6px;flex-wrap:wrap;';

      const dlLink = document.createElement('a');
      dlLink.href = dataUrl;
      dlLink.download = filename;
      dlLink.className = 'btn btn-primary';
      dlLink.style.cssText = 'padding:6px 12px;font-size:0.78rem;';
      dlLink.textContent = '⬇️ تنزيل مباشر';
      actions.appendChild(dlLink);

      const fileObj = new File([blob], filename, { type: blob.type || 'application/octet-stream' });
      if (navigator.canShare && navigator.canShare({ files: [fileObj] })) {
        const shareBtn = document.createElement('button');
        shareBtn.type = 'button';
        shareBtn.className = 'btn btn-tg';
        shareBtn.style.cssText = 'padding:6px 12px;font-size:0.78rem;';
        shareBtn.textContent = '📤 مشاركة / فتح بالتطبيق';
        shareBtn.addEventListener('click', async () => {
          try {
            await navigator.share({ files: [fileObj], title: filename });
          } catch (e) {}
        });
        actions.appendChild(shareBtn);
      }

      row.appendChild(info);
      row.appendChild(actions);
      readyFilesList.prepend(row);

      const a = document.createElement('a');
      a.href = window.location.protocol === 'file:' ? dataUrl : blobUrl;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      a.remove();
    }

    // ================= EXPORT .WASTICKERS =================
    exportWastickersBtn.addEventListener('click', async () => {
      if (!stickers.length) return;
      readyFilesList.innerHTML = '';
      const baseTitle = (packTitleInput.value.trim() || 'ملصقات_تيليجرام').replace(/[\/:*?"<>|]/g, '_');
      const author = packAuthorInput.value.trim() || 'GIF.S';
      const splitByType = document.getElementById('splitTypeCheck').checked;

      const groups = [];
      if (splitByType) {
        const animList = stickers.filter(s => s.isAnimated);
        const staticList = stickers.filter(s => !s.isAnimated);
        if (animList.length) groups.push({ label: animList.length && staticList.length ? `${baseTitle}_متحرك` : baseTitle, items: animList });
        if (staticList.length) groups.push({ label: animList.length && staticList.length ? `${baseTitle}_ثابت` : baseTitle, items: staticList });
      } else {
        groups.push({ label: baseTitle, items: [...stickers] });
      }

      for (const grp of groups) {
        const totalPacks = Math.ceil(grp.items.length / 30);
        for (let p = 0; p < totalPacks; p++) {
          const chunk = grp.items.slice(p * 30, (p + 1) * 30);
          while (chunk.length < 3) {
            chunk.push(chunk[chunk.length - 1]);
          }
          const suffix = totalPacks > 1 ? `_${p + 1}` : '';
          const packName = `${grp.label}${suffix}`;

          const zip = new JSZip();
          zip.file('title.txt', packName);
          zip.file('author.txt', author);

          const trayBlob = await createTrayPngBlob(chunk[0].url);
          if (trayBlob) zip.file('tray.png', trayBlob);

          chunk.forEach((stk, idx) => {
            zip.file(`${idx + 1}.webp`, stk.blob);
          });

          const outBlob = await zip.generateAsync({ type: 'blob', compression: 'DEFLATE' });
          await deliverGeneratedFile(outBlob, `${packName}.wastickers`);
          await new Promise(r => setTimeout(r, 500));
        }
      }
    });

    downloadSingleBtn.addEventListener('click', async () => {
      const stk = stickers.find(s => s.id === selectedStickerId);
      if (!stk) return;
      const cleanName = stk.name.replace(/\.[^.]+$/, '') + '.webp';
      await deliverGeneratedFile(stk.blob, cleanName);
    });

    exportZipWebpBtn.addEventListener('click', async () => {
      if (!stickers.length) return;
      const baseTitle = (packTitleInput.value.trim() || 'stickers_webp').replace(/[\/:*?"<>|]/g, '_');
      const zip = new JSZip();
      stickers.forEach((stk, i) => {
        zip.file(`${String(i + 1).padStart(3, '0')}.webp`, stk.blob);
      });
      const blob = await zip.generateAsync({ type: 'blob' });
      await deliverGeneratedFile(blob, `${baseTitle}_webp.zip`);
    });

    // ================= DRAG & DROP + FILE INPUT =================
    pickFilesBtn.addEventListener('click', e => {
      e.stopPropagation();
      fileInput.value = '';
      fileInput.click();
    });

    dropzone.addEventListener('click', () => {
      fileInput.value = '';
      fileInput.click();
    });

    fileInput.addEventListener('change', e => {
      handleIncomingFiles(e.target.files);
    });

    ['dragenter', 'dragover'].forEach(evt => {
      dropzone.addEventListener(evt, e => {
        e.preventDefault();
        dropzone.classList.add('dragover');
      });
    });

    ['dragleave', 'drop'].forEach(evt => {
      dropzone.addEventListener(evt, e => {
        e.preventDefault();
        dropzone.classList.remove('dragover');
      });
    });

    dropzone.addEventListener('drop', e => {
      if (e.dataTransfer && e.dataTransfer.files) {
        handleIncomingFiles(e.dataTransfer.files);
      }
    });

    // ================= TELEGRAM LINK FETCHER =================
    document.getElementById('fetchTgBtn').addEventListener('click', async () => {
      const rawPack = document.getElementById('tgPackInput').value.trim();
      const token = document.getElementById('tgTokenInput').value.trim();
      const alertEl = document.getElementById('tgCorsAlert');
      alertEl.classList.remove('show');

      if (!rawPack || !token) {
        alertEl.innerHTML = '⚠️ يرجى إدخال رابط الحزمة وتوكن البوت أولاً.';
        alertEl.classList.add('show');
        return;
      }

      const packName = rawPack.split('/').filter(Boolean).pop();
      try {
        alertEl.innerHTML = '⏳ جاري الاتصال بخوادم تيليجرام...';
        alertEl.classList.add('show');
        const res = await fetch(`https://api.telegram.org/bot${token}/getStickerSet?name=${encodeURIComponent(packName)}`);
        const data = await res.json();
        if (!data.ok) throw new Error(data.description || 'فشل جلب الحزمة');

        packTitleInput.value = data.result.title || packName;
        previewPackHeader.textContent = packTitleInput.value;

        const fetchedFiles = [];
        for (const st of data.result.stickers) {
          const fRes = await fetch(`https://api.telegram.org/bot${token}/getFile?file_id=${st.file_id}`);
          const fData = await fRes.json();
          if (fData.ok && fData.result.file_path) {
            const fileUrl = `https://api.telegram.org/file/bot${token}/${fData.result.file_path}`;
            const blob = await (await fetch(fileUrl)).blob();
            const ext = fData.result.file_path.split('.').pop();
            fetchedFiles.push(new File([blob], `${st.file_unique_id}.${ext}`));
          }
        }

        document.querySelector('[data-tab="tab-local"]').click();
        await handleIncomingFiles(fetchedFiles);
      } catch (err) {
        alertEl.innerHTML = `⚠️ المتصفح حظر الاتصال المباشر بـ Telegram API بسبب قيود CORS أو خطأ في التوكن (${err.message}).<br /><b>الحل الأسرع:</b> حمّل الحزمة كملف ZIP من بوت تيليجرام <code>@Stickerdownloadbot</code> وارفعه في التبويب الأول.`;
        alertEl.classList.add('show');
      }
    });

    // ================= COPY PYTHON SCRIPT =================
    document.getElementById('copyPyBtn').addEventListener('click', () => {
      const code = document.getElementById('pythonCodeBox').textContent;
      navigator.clipboard.writeText(code).then(() => {
        const btn = document.getElementById('copyPyBtn');
        btn.textContent = '✅ تم النسخ!';
        setTimeout(() => (btn.textContent = 'نسخ الكود'), 2000);
      });
    });
  </script>
</body>
</html>
'''

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_final)

print("Ready: index.html")