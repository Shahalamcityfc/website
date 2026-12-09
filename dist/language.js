'use strict';
(function () {
  const lang = document.documentElement.lang === 'ms' ? 'ms' : 'en';
  const malay = lang === 'ms';
  const params = new URLSearchParams(window.location.search);
  const explicit = params.get('lang');
  const valid = value => value === 'en' || value === 'ms';
  let saved = null;
  try { saved = window.localStorage.getItem('sacfc-language'); } catch (_) {}
  const desired = valid(explicit) ? explicit : malay ? 'ms' : saved === 'ms' ? 'ms' : 'en';
  if (valid(explicit) || malay) {
    try { window.localStorage.setItem('sacfc-language', desired); } catch (_) {}
  }
  if (desired !== lang) {
    const page = document.documentElement.dataset.page || 'index.html';
    const target = new URL((desired === 'ms' ? 'bm/' : '../') + page, window.location.href);
    target.search = window.location.search;
    target.hash = window.location.hash;
    window.location.replace(target.href);
  }
  function updateLanguageLinks() {
    document.querySelectorAll('[data-locale]').forEach(link => {
      const target = new URL(link.getAttribute('href'), window.location.href);
      target.search = window.location.search;
      target.searchParams.set('lang', link.dataset.locale);
      target.hash = window.location.hash;
      link.href = target.href;
    });
  }
  document.addEventListener('DOMContentLoaded', updateLanguageLinks);
  window.addEventListener('hashchange', updateLanguageLinks);
  document.addEventListener('click', event => {
    const link = event.target.closest('[data-locale]');
    if (!link) return;
    updateLanguageLinks();
    try { window.localStorage.setItem('sacfc-language', link.dataset.locale); } catch (_) {}
  });

  const prefill = {
    'Club and kit sponsorship': 'Penajaan kelab dan jersi',
    'Academy and community sponsorship': 'Penajaan akademi dan komuniti',
    'Products and services partnership': 'Kerjasama produk dan perkhidmatan'
  };
  window.SACFC_I18N = {
    lang,
    openMenu: malay ? 'Buka menu' : 'Open menu',
    closeMenu: malay ? 'Tutup menu' : 'Close menu',
    contactPerson: malay ? 'Nama pegawai untuk dihubungi' : 'Contact person',
    nameRequired: malay ? 'Sila masukkan nama anda.' : 'Please enter your name.',
    messageReady: malay ? 'Mesej anda sudah disediakan. Semak dan tekan Hantar dalam WhatsApp. ' : 'Your message is ready. Review it and press Send in WhatsApp. ',
    openMessage: malay ? 'Buka mesej anda yang telah disediakan' : 'Open your prepared message',
    prefillMessage: value => malay && prefill[value] ? prefill[value] : value,
    buildMessage: ({name, topic, academy, category, organisation, partnership, message}) => [
      malay ? 'Salam Shah Alam City FC,' : 'Hello Shah Alam City FC,', '',
      (malay ? 'Nama: ' : 'Name: ') + name,
      (malay ? 'Pertanyaan: ' : 'Enquiry: ') + topic,
      ...(organisation ? [(malay ? 'Organisasi: ' : 'Organisation: ') + organisation] : []),
      ...(partnership ? [(malay ? 'Jenis kerjasama: ' : 'Partnership: ') + partnership] : []),
      ...(academy && category ? [(malay ? 'Kategori umur: ' : 'Age group: ') + category] : []),
      ...(message ? ['', message] : []), '',
      academy ? (malay ? 'Boleh kongsikan jadual sesi percubaan, yuran, lokasi dan kekosongan terkini? Terima kasih.' : 'Could you share the current trial schedule, fees, location and availability? Thank you.') :
        (malay ? 'Sila maklumkan cara untuk membincangkan perkara ini dengan lebih lanjut. Terima kasih.' : 'Please let me know how we can discuss this further. Thank you.')
    ].join('\n')
  };
})();
