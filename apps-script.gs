// Sığma testi: cevapları bu Google Sheet'e yazan küçük web uygulaması.
// Kurulum: Uzantılar → Apps Script → bu kodu yapıştır → Dağıt → Yeni dağıtım →
// Tür: Web uygulaması, Çalıştıran: Ben, Erişim: Herkes → Dağıt → URL'yi kopyala.

const SHEET_P = 'katilimcilar';
const SHEET_C = 'karsilastirmalar';
// Not: 'grup' sütunu katılımcının yaş aralığını tutar.

function sheet_(name, header) {
  const ss = SpreadsheetApp.getActive();
  let s = ss.getSheetByName(name);
  if (!s) { s = ss.insertSheet(name); s.appendRow(header); s.setFrozenRows(1); }
  return s;
}

// Hücreye formül olarak yazılmasın diye (=, +, -, @ ile başlayan metinler)
function safe_(v) {
  if (typeof v !== 'string') return v;
  v = v.slice(0, 1000);
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const d = JSON.parse(e.postData.contents);
    const p = sheet_(SHEET_P, ['zaman', 'katilimci', 'grup', 'cinsiyet', 'boy_cm', 'el_cm', 'sure_sn', 'cihaz']);
    p.appendRow([new Date(), safe_(d.id), safe_(d.grup), safe_(d.cinsiyet),
                 d.boy === null ? '' : Number(d.boy), d.el === null ? '' : Number(d.el),
                 Number(d.sure) || '', safe_(d.cihaz)]);
    const c = sheet_(SHEET_C, ['katilimci', 'sira', 'sol', 'sag', 'secilen', 'sure_ms', 'neden']);
    const rows = (d.cevaplar || []).map(a => [safe_(d.id), Number(a.sira), safe_(a.sol), safe_(a.sag),
                                             safe_(a.secilen), Number(a.ms), safe_(a.neden || '')]);
    // her yeni katılımcıdan önce 2 boş satır: katılımcılar birbirine karışmasın
    const start = c.getLastRow() > 1 ? c.getLastRow() + 3 : c.getLastRow() + 1;
    if (rows.length) c.getRange(start, 1, rows.length, 7).setValues(rows);
    return ContentService.createTextOutput(JSON.stringify({ ok: true }))
      .setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}

function doGet() {
  const read = n => {
    const s = SpreadsheetApp.getActive().getSheetByName(n);
    return s ? s.getDataRange().getValues() : [];
  };
  return ContentService.createTextOutput(JSON.stringify({
    katilimcilar: read(SHEET_P),
    karsilastirmalar: read(SHEET_C)
  })).setMimeType(ContentService.MimeType.JSON);
}
