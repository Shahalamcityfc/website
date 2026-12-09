'use strict';
const $ = (selector, context = document) => context.querySelector(selector);
const $$ = (selector, context = document) => [...context.querySelectorAll(selector)];
const language = window.SACFC_I18N;
const menuButton = $('.menu-toggle');
const nav = $('#main-nav');
const clubToggle = $('.nav-submenu-toggle');
const clubMenu = $('#club-menu');
function closeClubMenu() {
  clubToggle?.setAttribute('aria-expanded', 'false');
  if (clubMenu) clubMenu.hidden = true;
}
function openClubMenu() {
  clubToggle?.setAttribute('aria-expanded', 'true');
  if (clubMenu) clubMenu.hidden = false;
}
clubToggle?.addEventListener('click', () => {
  if (clubToggle.getAttribute('aria-expanded') === 'true') closeClubMenu();
  else openClubMenu();
});
clubToggle?.addEventListener('keydown', event => {
  if (event.key === 'ArrowDown') {
    event.preventDefault();
    openClubMenu();
    $('a', clubMenu)?.focus();
  }
});
$('.nav-group')?.addEventListener('focusout', event => {
  if (!event.currentTarget.contains(event.relatedTarget)) closeClubMenu();
});
function closeMenu() {
  closeClubMenu();
  if (!menuButton || !nav) return;
  menuButton.setAttribute('aria-expanded', 'false');
  menuButton.setAttribute('aria-label', language.openMenu);
  nav.classList.remove('is-open');
}
menuButton?.addEventListener('click', () => {
  const open = menuButton.getAttribute('aria-expanded') !== 'true';
  menuButton.setAttribute('aria-expanded', String(open));
  menuButton.setAttribute('aria-label', open ? language.closeMenu : language.openMenu);
  nav.classList.toggle('is-open', open);
});
if (nav) $$('a', nav).forEach(link => link.addEventListener('click', closeMenu));
document.addEventListener('click', event => {
  if (!event.target.closest('.nav-group')) closeClubMenu();
  if (!event.target.closest('.site-header')) closeMenu();
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && clubToggle?.getAttribute('aria-expanded') === 'true') {
    closeClubMenu();
    clubToggle.focus();
    return;
  }
  if (event.key === 'Escape' && nav?.classList.contains('is-open')) {
    closeMenu();
    menuButton.focus();
  }
});
window.matchMedia('(min-width: 1051px)').addEventListener('change', closeMenu);

const heroControls = $$('[data-slide]');
heroControls.forEach(button => button.addEventListener('click', () => {
  const index = Number(button.dataset.slide);
  $$('.hero-slide').forEach((slide, i) => slide.classList.toggle('is-active', i === index));
  heroControls.forEach((control, i) => {
    control.classList.toggle('is-active', i === index);
    control.setAttribute('aria-pressed', String(i === index));
  });
}));

$$('[role="tablist"]').forEach(list => {
  const tabs = $$('[role="tab"]', list);
  function activate(tab) {
    tabs.forEach(item => {
      const selected = item === tab;
      item.setAttribute('aria-selected', String(selected));
      item.tabIndex = selected ? 0 : -1;
      const panel = document.getElementById(item.getAttribute('aria-controls'));
      if (panel) panel.hidden = !selected;
    });
  }
  tabs.forEach(tab => tab.addEventListener('click', () => activate(tab)));
  list.addEventListener('keydown', event => {
    if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
    const index = tabs.indexOf(document.activeElement);
    if (index < 0) return;
    event.preventDefault();
    const next = event.key === 'Home' ? 0 : event.key === 'End' ? tabs.length - 1 :
      (index + (event.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length;
    tabs[next].focus();
    activate(tabs[next]);
  });
});

const galleryButtons = $$('.gallery-item');

const galleryDialog = $('#gallery-dialog');
let activePhotos = [];
let photoIndex = 0;
function showPhoto(index) {
  if (!activePhotos.length) return;
  photoIndex = (index + activePhotos.length) % activePhotos.length;
  const button = activePhotos[photoIndex];
  $('#gallery-image').src = button.dataset.photo;
  $('#gallery-image').alt = $('img', button).alt;
  $('#gallery-caption').textContent = button.dataset.caption;
  $('#gallery-count').textContent = (photoIndex + 1) + ' / ' + activePhotos.length;
}
galleryButtons.forEach(button => button.addEventListener('click', () => {
  const grid = button.closest('.gallery-grid');
  activePhotos = $$('.gallery-item', grid).filter(item => !item.hidden);
  showPhoto(activePhotos.indexOf(button));
  galleryDialog.showModal();
  document.body.classList.add('modal-open');
}));
if (galleryDialog) {
  $('.dialog-close', galleryDialog).addEventListener('click', () => galleryDialog.close());
  $('.photo-prev', galleryDialog).addEventListener('click', () => showPhoto(photoIndex - 1));
  $('.photo-next', galleryDialog).addEventListener('click', () => showPhoto(photoIndex + 1));
  galleryDialog.addEventListener('close', () => document.body.classList.remove('modal-open'));
  galleryDialog.addEventListener('click', event => {
    if (event.target !== galleryDialog) return;
    const rect = galleryDialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) galleryDialog.close();
  });
  document.addEventListener('keydown', event => {
    if (!galleryDialog.open) return;
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      showPhoto(photoIndex + (event.key === 'ArrowRight' ? 1 : -1));
    }
  });
}

const form = $('#enquiry-form');
if (form) {
  const topic = $('#enquiry-topic');
  const category = $('#age-group');
  const messageInput = $('#enquiry-message');
  const nameInput = $('#contact-name');
  const nameLabel = $('#contact-name-label');
  const defaultNameLabel = nameLabel.textContent;
  const sponsorFields = $('#sponsorship-fields');
  const organisation = $('#sponsor-organisation');
  const partnership = $('#partnership-type');
  const params = new URLSearchParams(window.location.search);
  const allowedTopics = [...topic.options].map(option => option.value);
  const allowedCategories = [...category.options].map(option => option.value);
  if (allowedTopics.includes(params.get('topic'))) topic.value = params.get('topic');
  if (allowedCategories.includes(params.get('category'))) category.value = params.get('category');
  if ([...partnership.options].some(option => option.value === params.get('partnership'))) {
    partnership.value = params.get('partnership');
  }
  if (params.has('message')) messageInput.value = language.prefillMessage(params.get('message').slice(0, 800));
  function updateTopic() {
    $('#age-field').hidden = topic.value !== 'Academy';
    const sponsoring = topic.value === 'Sponsorship';
    sponsorFields.hidden = !sponsoring;
    sponsorFields.disabled = !sponsoring;
    nameLabel.textContent = sponsoring ? language.contactPerson : defaultNameLabel;
  }
  topic.addEventListener('change', updateTopic);
  updateTopic();
  nameInput.addEventListener('input', () => nameInput.setCustomValidity(''));
  form.addEventListener('submit', event => {
    event.preventDefault();
    const name = nameInput.value.trim().replace(/\s+/g, ' ');
    if (name.length < 2) {
      nameInput.setCustomValidity(language.nameRequired);
      nameInput.reportValidity();
      return;
    }
    nameInput.setCustomValidity('');
    const message = language.buildMessage({
      name, topic: topic.selectedOptions[0].textContent,
      academy: topic.value === 'Academy',
      category: category.value ? category.selectedOptions[0].textContent : '',
      organisation: sponsorFields.disabled ? '' : organisation.value.trim(),
      partnership: sponsorFields.disabled || !partnership.value ? '' : partnership.selectedOptions[0].textContent,
      message: messageInput.value.trim()
    });
    const academyEnquiry = topic.value === 'Academy' && category.value !== 'U18';
    const recipient = academyEnquiry ? '60183676442' : '60103865366';
    const url = 'https://wa.me/' + recipient + '?text=' + encodeURIComponent(message);
    const link = Object.assign(document.createElement('a'), {href: url, target: '_blank', rel: 'noopener noreferrer'});
    document.body.append(link);
    link.click();
    link.remove();
    const status = $('#form-status');
    status.replaceChildren(document.createTextNode(language.messageReady));
    const fallback = Object.assign(document.createElement('a'), {href: url, target: '_blank', rel: 'noopener noreferrer', textContent: language.openMessage});
    status.append(fallback);
  });
}
const year = $('#copyright-year');
if (year) year.textContent = String(new Date().getFullYear());
