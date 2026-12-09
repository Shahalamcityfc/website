"""Small monochrome SVG marks for the club's official social links."""

MARKS = {
    'Instagram': '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/>',
    'Facebook': '<path fill="currentColor" stroke="none" d="M14.1 22v-8.7H17l.5-3.6h-3.4V7.4c0-1 .3-1.8 1.8-1.8h1.9V2.3C17.5 2.2 16.4 2 15.1 2c-2.7 0-4.6 1.7-4.6 4.8v2.9H7.4v3.6h3.1V22z"/>',
    'TikTok': '<path fill="currentColor" stroke="none" d="M16.2 2h-3.3v13.3a3.2 3.2 0 1 1-3.2-3.2c.3 0 .6 0 .9.1V8.8a6.6 6.6 0 1 0 5.6 6.5V8.5a9.4 9.4 0 0 0 5 1.5V6.6A5.8 5.8 0 0 1 16.2 2z"/>',
    'Threads': '<path d="M19.5 7.4C18.4 3.9 15.7 2.5 12 2.5c-5.3 0-8.4 3.4-8.4 9.5s3.1 9.5 8.4 9.5c4.2 0 7.2-2.2 7.2-5.7 0-3.2-2.6-5.2-6.3-5.2-2.8 0-4.6 1.1-4.6 3 0 1.5 1.2 2.5 3 2.5 2.7 0 4.3-1.8 4.3-4.9 0-3-1.3-4.8-3.7-4.8-1.5 0-2.6.6-3.2 1.8"/>',
    'YouTube': '<rect x="2" y="5" width="20" height="14" rx="4"/><path fill="currentColor" stroke="none" d="m10 8.5 6 3.5-6 3.5z"/>',
    'WhatsApp Channel': '<path d="M20.4 11.6a8.7 8.7 0 0 1-12.9 7.7L3 20.7l1.4-4.3a8.7 8.7 0 1 1 16-4.8z"/><path d="m8 7.5 1.4-.4 1.2 2.6-1.1 1.1c.7 1.5 1.8 2.6 3.4 3.3l1.1-1.2 2.5 1.2-.3 1.5c-.2.9-1 1.4-1.9 1.2-4-.7-7.2-3.9-7.9-7.9-.2-.7.5-1.2 1.6-1.4z"/>',
}


def social_icon(label):
    platform = 'Instagram' if label == 'Instagram SACFC Academy' else label
    return (f'<svg class="social-icon" xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 24 24" width="18" height="18" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true" focusable="false">{MARKS[platform]}</svg>')
