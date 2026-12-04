/* Drafts are created on-device. No form action, analytics, API, or storage. */
(() => {
  'use strict';
  const root = document.querySelector('.rq');
  if (!root) return;
  const cfg = JSON.parse(root.dataset.rqConfig);
  const form = root.querySelector('form');
  const review = root.querySelector('[data-draft]');
  const text = root.querySelector('[data-draft-body]');
  const email = root.querySelector('[data-draft-email]');
  const status = root.querySelector('[data-draft-status]');
  const download = root.querySelector('[data-draft-download]');
  const job = root.dataset.rqMode === 'careers';
  const to = 'info@zndco.com';
  const subject = cfg.subjects[job ? 1 : 0];
  const input = name => form.elements.namedItem(name);
  const container = name => form.querySelector('[data-field="' + name + '"]');
  const show = (name, visible) => {
    container(name).hidden = !visible;
    input(name).disabled = !visible;
  };
  const cv = job ? input('cv') : null;
  const types = {pdf:'application/pdf',doc:'application/msword',docx:'application/vnd.openxmlformats-officedocument.wordprocessingml.document'};
  const ext = file => file?.name.toLowerCase().match(/\.(pdf|docx?)$/)?.[1];
  const checkCv = () => {
    const file = cv.files[0];
    cv.setCustomValidity(file && (!ext(file) || file.size > 5 * 1024 * 1024 || !file.size) ? cfg.file_error : '');
  };
  let draftBody = '', draftRevision = 0;
  const invalidate = () => {
    draftRevision++;
    review.hidden = true;
    status.textContent = '';
    draftBody = '';
  };

  if (job) {
    cv.addEventListener('change', () => {
      checkCv();
      if (cv.validationMessage && cv.files.length) cv.reportValidity();
    });
  } else {
    const svc = input('service'), when = input('timing'), qty = input('quantity');
    const serviceKeys = ['catering','construction','logistics','fleet','hospitality','other'];
    const kinds = input('service_kind'), unit = input('unit');
    const resetChoices = (field, values, empty) => {
      field.replaceChildren(new Option(empty,''), ...values.map(v => new Option(v,v)));
    };
    const syncService = () => {
      const record = cfg.tail[serviceKeys.indexOf(svc.value)];
      const shown = !!record;
      show('service_kind', shown);
      show('quantity', shown);
      show('unit', shown);
      qty.value = '';
      unit.required = false;
      resetChoices(kinds, record?.[0] ?? [], cfg.select);
      resetChoices(unit, record?.[1] ?? [], '—');
      form.querySelector('[data-detail-hint]').textContent = record?.[2] ?? '';
    };
    const start = input('start');
    const now = new Date();
    start.min = [now.getFullYear(), String(now.getMonth()+1).padStart(2,'0'), String(now.getDate()).padStart(2,'0')].join('-');
    const syncDate = () => {
      show('start', when.value === '3');
      if (start.disabled) start.value = '';
    };
    const syncUnit = () => {
      unit.required = qty.value !== '';
      container('unit').querySelector('label small').hidden = unit.required;
      if (!unit.required) unit.value = '';
    };
    svc.addEventListener('change', () => {syncService();syncUnit();});
    when.addEventListener('change', syncDate);
    qty.addEventListener('input', syncUnit);
    const preset = new URLSearchParams(location.search).get('service');
    if (serviceKeys.includes(preset)) svc.value = preset;
    syncService();
    syncDate();
    syncUnit();
  }
  form.addEventListener('input', invalidate);
  form.addEventListener('change', invalidate);
  form.addEventListener('submit', event => {
    event.preventDefault();
    if (cv) {checkCv();if (!form.reportValidity()) return;}
    const fields = [...form.elements].filter(el => el.name && !el.disabled);
    const lines = fields.flatMap(el => {
      const label = container(el.name).querySelector('[data-label]').dataset.label;
      const value = el.type === 'file' ? el.files[0]?.name :
        el.tagName === 'SELECT' && el.value ? el.selectedOptions[0].textContent :
          el.value.trim();
      return value ? [label + ': ' + value] : [];
    });
    draftBody = [subject, '', ...lines].join('\r\n');
    text.textContent = draftBody;
    email.href = 'mailto:' + to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(draftBody);
    status.textContent = '';
    review.hidden = false;
    root.querySelector('#rq-review-title').focus();
  });

  root.querySelector('[data-draft-copy]').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(draftBody);status.textContent = cfg.copied; }
    catch { status.textContent = cfg.copyfail; }
  });

  const b64 = bytes => {
    let encoded = '';
    // Each non-final chunk is divisible by 3, avoiding interior base64 padding.
    for (let i=0; i<bytes.length; i+=24576) encoded += btoa(String.fromCharCode(...bytes.subarray(i,i+24576)));
    return encoded;
  };
  const encode = value => b64(new TextEncoder().encode(value));
  const wrap = value => (value.match(/.{1,76}/g) || []).join('\r\n');
  if (download) download.addEventListener('click', async () => {
    if (!draftBody || download.disabled) return;
    const file = cv.files[0], extension = ext(file);
    checkCv();
    if (!extension || !cv.validity.valid) return;
    const body = draftBody, revision = draftRevision;
    download.disabled = true;
    status.textContent = cfg.processing;
    try {
      const bytes = new Uint8Array(await file.arrayBuffer());
      if (revision !== draftRevision) return;
      const boundary = 'ZNDCO_' + Date.now().toString(36) + '_' + Math.random().toString(36).slice(2);
      const mime = [
        'X-Unsent: 1','To: ' + to,
        'Subject: =?UTF-8?B?' + encode(subject) + '?=', 'MIME-Version: 1.0',
        'Content-Type: multipart/mixed; boundary="' + boundary + '"','',
        '--' + boundary,'Content-Type: text/plain; charset=UTF-8',
        'Content-Transfer-Encoding: base64','',wrap(encode(body)),
        '--' + boundary,'Content-Type: ' + types[extension],
        'Content-Disposition: attachment; filename="CV.' + extension + '"',
        'Content-Transfer-Encoding: base64','',wrap(b64(bytes)),
        '--' + boundary + '--',''
      ].join('\r\n');
      const url = URL.createObjectURL(new Blob([mime],{type:'message/rfc822'}));
      const a = document.createElement('a');
      a.href = url;
      a.download = 'ZNDCO-job-application.eml';
      document.body.append(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 30000);
      status.textContent = cfg.saved;
    } catch { if (revision === draftRevision) status.textContent = cfg.readfail; }
    finally { download.disabled = false; }
  });
  form.hidden = false;
})();
