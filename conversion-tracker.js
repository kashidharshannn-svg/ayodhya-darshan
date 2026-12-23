/**
 * Ayodhya Dharshan - Conversion & Engagement Tracker
 * - Confirmed enquiries (#yatraForm Web3Forms success) fire `generate_lead`.
 * - WhatsApp button clicks and quick-WhatsApp forms fire `whatsapp_click` separately.
 * - Direct phone link clicks fire `phone_click`.
 */
(function() {
  function trackEvent(eventName, params) {
    if (typeof window.gtag === 'function') {
      window.gtag('event', eventName, Object.assign({ transport_type: 'beacon' }, params));
    }
  }

  window.ayodhyaTrackConfirmedLead = function(label) {
    trackEvent('generate_lead', {
      event_category: 'Enquiry',
      event_label: label || document.title || 'Ayodhya Tour Enquiry',
      value: 1
    });
  };

  window.ayodhyaTrackWhatsApp = function(label, source) {
    trackEvent('whatsapp_click', {
      event_category: 'WhatsApp',
      event_label: label || document.title || 'Ayodhya Tour Package',
      source: source || 'whatsapp_link'
    });
  };

  function initFormHandlers() {
    document.querySelectorAll('form').forEach(form => {
      // Skip forms with dedicated Web3Forms or inline WhatsApp submit handlers
      if (form.id === 'yatraForm' || form.dataset.waHandled === '1') return;

      // Never allow native GET query parameters with personal info in thankyou.html URLs
      if ((form.getAttribute('method') || '').toUpperCase() === 'GET') {
        form.setAttribute('method', 'POST');
      }

      form.addEventListener('submit', function(e) {
        e.preventDefault();

        const nameInput = this.querySelector('[name="name"], [name="fullname"], input[name*="name"], input[type="text"]');
        const phoneInput = this.querySelector('[name="phone"], [name="tel"], input[name*="phone"], input[type="tel"]');
        const dateInput = this.querySelector('[name="date"], [name="dates"], input[name*="date"], input[type="date"]');

        const name = nameInput ? nameInput.value : 'Guest';
        const phone = phoneInput ? phoneInput.value : '';
        const date = dateInput ? dateInput.value : 'Upcoming';

        let pkg = document.title.split('|')[0].split(':')[0] || 'Ayodhya Tour Package';
        pkg = pkg.replace(/[\n\r]/g, ' ').trim();

        // Direct WhatsApp inquiry URL targeting +919235222399
        const waText = `Hi Ayodhya Dharshan! New Inquiry:\nPackage: ${pkg}\nName: ${name}\nPhone: ${phone}\nTravel Date: ${date}`;
        const waUrl = `https://wa.me/919235222399?text=${encodeURIComponent(waText)}`;

        // Quick-WhatsApp forms are WhatsApp redirects, NOT confirmed Web3Forms leads
        trackEvent('whatsapp_click', {
          event_category: 'WhatsApp',
          event_label: pkg,
          source: 'quick_whatsapp_form'
        });

        window.location.href = waUrl;
      });
    });
  }

  // Track direct WhatsApp & Phone link clicks separately from confirmed enquiries
  document.addEventListener('click', function(e) {
    const anchor = e.target.closest('a');
    if (!anchor) return;
    const href = anchor.getAttribute('href') || anchor.href || '';
    const pagePath = window.location.pathname.split('/').pop() || 'index.html';

    if (href.includes('wa.me') || anchor.classList.contains('whatsapp-float') || anchor.classList.contains('cta-whatsapp')) {
      trackEvent('whatsapp_click', {
        event_category: 'WhatsApp',
        event_label: pagePath,
        source: 'whatsapp_link'
      });
    } else if (href.startsWith('tel:')) {
      trackEvent('phone_click', {
        event_category: 'Phone',
        event_label: pagePath
      });
    }
  });

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initFormHandlers);
  } else {
    initFormHandlers();
  }
})();
