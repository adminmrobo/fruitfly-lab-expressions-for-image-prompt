// 관리자 보기: admin/baseline.enc.json 을 암호 문구로 풀어 공통 수위 기준선을 채운다.
// 평문은 저장소에 없다. 풀린 값은 이 탭 안에서만 쓰고 저장하지 않는다.
(() => {
  const b64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
  let SECRET = null;
  async function unlock(pass) {
    const enc = await (await fetch(document.body.dataset.root + 'admin/baseline.enc.json', {cache: 'no-store'})).json();
    const base = await crypto.subtle.importKey('raw', new TextEncoder().encode(pass), 'PBKDF2', false, ['deriveKey']);
    const key = await crypto.subtle.deriveKey({name: 'PBKDF2', salt: b64(enc.salt), iterations: enc.iter, hash: 'SHA-256'},
      base, {name: 'AES-GCM', length: 256}, false, ['decrypt']);
    const pt = await crypto.subtle.decrypt({name: 'AES-GCM', iv: b64(enc.iv)}, key, b64(enc.ct));
    return JSON.parse(new TextDecoder().decode(pt));
  }
  // 공개 프롬프트의 표시 → 관리자 값
  function fill(p, meta) {
    const s = SECRET; if (!s) return p;
    let line1 = meta.teacher_adult ? s.age_teacher : s.age_default;
    let line2 = s.broadcast + (meta.swim ? ' ' + s.swim : '');
    return p.replace('{{LOW_ANGLE}}', meta.low_angle ? s.low_angle : '')
            .replace('{{BASELINE}}', [line1, line2, s.school_look, s.cosplay].join('\n'));
  }
  window.LabAdmin = {
    get on() { return !!SECRET; },
    fill,
    async tryUnlock(pass) { SECRET = await unlock(pass); document.dispatchEvent(new Event('lab-admin')); }
  };
})();
