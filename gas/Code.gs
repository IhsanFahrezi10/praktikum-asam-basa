/**
 * Penerima hasil praktikum -> email dindadwiii.4233131020@mhs.unimed.ac.id
 * Cara pasang: lihat PANDUAN_PEMASANGAN.md
 */
const TO = 'dindadwiii.4233131020@mhs.unimed.ac.id';
const MAX_TEXT = 200000;            // batas total karakter jawaban
const MAX_PDF_B64 = 11 * 1024 * 1024; // batas lampiran (base64)

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
function esc_(s) {
  return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; });
}
function doGet() { return json_({ ok: true, info: 'Penerima hasil praktikum aktif' }); }

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    const nama = String(d.nama || '').trim().slice(0, 100);
    const kelas = String(d.kelas || '').trim().slice(0, 50);
    if (!nama || !kelas) return json_({ ok: false, error: 'Nama dan kelas wajib diisi.' });
    if (!Array.isArray(d.sections)) return json_({ ok: false, error: 'Format data salah.' });

    let total = 0;
    let html = '<div style="font-family:Arial,sans-serif;max-width:800px">' +
      '<h2 style="color:#0B6B57">Hasil Praktikum Asam Basa</h2>' +
      '<p><b>Nama:</b> ' + esc_(nama) + '<br><b>Kelas:</b> ' + esc_(kelas) + '<br><b>Waktu kirim:</b> ' + esc_(d.waktu) + '</p>';
    d.sections.forEach(function (s) {
      html += '<h3 style="color:#1D4E9E;border-bottom:2px solid #E8B230">' + esc_(s.title) + '</h3>';
      (s.rows || []).forEach(function (r) {
        const v = String(r[1] || ''); total += v.length;
        html += '<p style="margin:6px 0"><b>' + esc_(r[0]) + '</b><br><span style="white-space:pre-wrap;border-left:3px solid #15876D;padding-left:8px;display:block">' +
          (esc_(v) || '<i>(kosong)</i>') + '</span></p>';
      });
    });
    html += '</div>';
    if (total > MAX_TEXT) return json_({ ok: false, error: 'Jawaban terlalu panjang.' });

    const safe = nama.replace(/[^\w]+/g, '_');
    const attachments = [Utilities.newBlob('<meta charset="utf-8">' + html, 'text/html', 'x.html').getAs('application/pdf').setName('Hasil_Praktikum_' + safe + '.pdf')];
    if (d.pdfBase64) {
      if (String(d.pdfBase64).length > MAX_PDF_B64) return json_({ ok: false, error: 'Lampiran PDF terlalu besar.' });
      attachments.push(Utilities.newBlob(Utilities.base64Decode(d.pdfBase64), 'application/pdf', 'PDF_Terisi_' + safe + '.pdf'));
    }
    MailApp.sendEmail({ to: TO, subject: 'Hasil Praktikum Asam Basa - ' + nama + ' (' + kelas + ')', htmlBody: html, attachments: attachments });
    return json_({ ok: true });
  } catch (err) {
    return json_({ ok: false, error: String(err) });
  }
}

