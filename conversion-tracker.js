/**
 * Ayodhya Dharshan - GA4 Conversion, Engagement & Web3Forms Handler
 * Measurement ID: G-HN8VZ8DYLD (Google Ads intentionally omitted)
 * Events:
 *   - page_view: collected automatically by gtag('config', 'G-HN8VZ8DYLD') in <head> (no duplicate call)
 *   - form_start: collected automatically once per form by GA4 Enhanced Measurement (em_form) on G-HN8VZ8DYLD (no duplicate custom call)
 *   - package_view: fired once per load on package landing pages
 *   - generate_lead: fired ONLY after confirmed Web3Forms success (200 && data.success)
 *   - callback_request: fired ONLY after confirmed homepage callback Web3Forms success
 *   - whatsapp_click: fired on wa.me links or WhatsApp-only quick forms (never sends prefilled ?text= or PII)
 *   - phone_click: fired on tel: links
 * Privacy: zero customer PII or prefilled WhatsApp messages are ever sent in gtag event payloads or thankyou.html URLs.
 */
(function() {
  const WEB3FORMS_ACCESS_KEY = 'eb6a0bc1-cc9b-48a4-8cee-7cd94d93ac27';
  const PAGE_PATH = window.location.pathname.split('/').pop() || 'index.html';
  const PII_KEY_RE = /^(name|fullname|full_name|fname|lname|phone|mobile|tel|contact|whatsapp|wa|email|mail|e-mail|msg|message|text|body|notes|comment|pickup|address|date|dates|travel_date|checkin|people|travellers|guests|pax|customer|user|lead|lead_id|otp|token)$/i;

  function sanitizeParams(params) {
    const safe = {};
    Object.keys(params || {}).forEach(function(key) {
      if (PII_KEY_RE.test(key)) return;
      const val = params[key];
      if (typeof val === 'string') {
        if (/^https?:\/\/(wa\.me|api\.whatsapp\.com)\//i.test(val)) {
          safe[key] = val.split('?')[0];
          return;
        }
        if (/@/.test(val) || /\b\d{10,}\b/.test(val.replace(/[\s\-()+]/g, ''))) {
          return;
        }
        if (/^https?:\/\//i.test(val) && val.indexOf('?') !== -1) {
          safe[key] = val.split('?')[0];
          return;
        }
      }
      safe[key] = val;
    });
    return safe;
  }

  function trackEvent(eventName, params) {
    if (typeof window.gtag === 'function') {
      const payload = sanitizeParams(Object.assign({
        send_to: 'G-HN8VZ8DYLD',
        page_path: window.location.pathname || '/',
        transport_type: 'beacon'
      }, params || {}));
      window.gtag('event', eventName, payload);
    }
  }

  function cleanLabel(text, fallback) {
    return String(text || fallback || 'Ayodhya Tour Package').replace(/[\n\r]/g, ' ').trim();
  }

  window.ayodhyaTrackConfirmedLead = function(label, extra) {
    trackEvent('generate_lead', Object.assign({
      event_category: 'Enquiry',
      event_label: cleanLabel(label, document.title),
      value: 1
    }, extra || {}));
  };

  window.ayodhyaTrackCallbackRequest = function(label, extra) {
    trackEvent('callback_request', Object.assign({
      event_category: 'Enquiry',
      event_label: cleanLabel(label, 'Homepage Callback'),
      value: 1
    }, extra || {}));
  };

  window.ayodhyaTrackWhatsApp = function(label, source) {
    trackEvent('whatsapp_click', {
      event_category: 'WhatsApp',
      event_label: cleanLabel(label, PAGE_PATH),
      source: source || 'whatsapp_link'
    });
  };

  function trackPackageViewOnce() {
    if (window.__ayodhyaPkgViewTracked) return;
    const isPackagePage = /-tour-package\.html$|^ayodhya-same-day-tour\.html$/.test(PAGE_PATH)
      || Boolean(document.querySelector('meta[name="package-page"]'));
    if (!isPackagePage) return;

    window.__ayodhyaPkgViewTracked = true;
    const pkgName = cleanLabel(document.title.split('|')[0].split(':')[0], PAGE_PATH);
    trackEvent('package_view', {
      event_category: 'Package',
      event_label: pkgName,
      package_name: pkgName
    });
  }

  function ensureFormErrorBox(form) {
    let errBox = form.querySelector('.form-error') || document.getElementById('formError');
    if (!errBox) {
      errBox = document.createElement('div');
      errBox.className = 'form-error';
      errBox.setAttribute('role', 'alert');
      errBox.style.cssText = 'display:none; background:#fef2f2; border:1px solid #fecaca; color:#991b1b; padding:12px 14px; border-radius:8px; margin-bottom:14px; font-size:0.92rem; line-height:1.5;';
      form.parentNode.insertBefore(errBox, form);
    }
    return errBox;
  }

  function attachWeb3FormsHandler(form) {
    if (form.dataset.web3Bound === '1') return;
    form.dataset.web3Bound = '1';

    if ((form.getAttribute('method') || '').toUpperCase() === 'GET') {
      form.setAttribute('method', 'POST');
    }

    const errBox = ensureFormErrorBox(form);
    const isCallback = form.dataset.callback === 'true' || form.id === 'homepageCallbackForm';

    form.addEventListener('submit', function(e) {
      e.preventDefault();
      errBox.style.display = 'none';
      errBox.textContent = '';

      if (typeof form.checkValidity === 'function' && !form.checkValidity()) {
        if (typeof form.reportValidity === 'function') form.reportValidity();
        return;
      }

      const nameEl = form.querySelector('[name="name"]');
      const phoneEl = form.querySelector('[name="phone"]');
      const emailEl = form.querySelector('[name="email"]');
      const cityEl = form.querySelector('[name="city"], [name="destination"], [name="package"]');
      const peopleEl = form.querySelector('[name="people"]');
      const datesEl = form.querySelector('[name="dates"], [name="date"]');
      const modeEl = form.querySelector('[name="travel_mode"]');
      const msgEl = form.querySelector('[name="msg"], [name="message"]');

      const nameVal = (nameEl && nameEl.value ? nameEl.value : '').trim();
      const phoneVal = (phoneEl && phoneEl.value ? phoneEl.value : '').trim();
      if (!nameVal || !phoneVal) {
        if (typeof form.reportValidity === 'function') form.reportValidity();
        return;
      }

      const cityVal = cleanLabel(cityEl && cityEl.value ? cityEl.value : document.title.split('|')[0], 'Ayodhya Tour Package');
      const peopleVal = (peopleEl && peopleEl.value ? peopleEl.value : '2').trim();
      const datesVal = (datesEl && datesEl.value ? datesEl.value : 'Flexible / Not Specified').trim();
      const modeVal = modeEl && modeEl.value ? modeEl.value : '';
      const emailVal = emailEl && emailEl.value ? emailEl.value.trim() : '';
      const msgVal = msgEl && msgEl.value ? msgEl.value.trim() : '';

      const submitBtn = form.querySelector('button[type="submit"], input[type="submit"]');
      const originalHtml = submitBtn ? submitBtn.innerHTML : '';
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = 'Sending...';
      }

      fetch('https://api.web3forms.com/submit', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json'
        },
        body: JSON.stringify({
          access_key: WEB3FORMS_ACCESS_KEY,
          name: nameVal,
          phone: phoneVal,
          email: emailVal,
          destination: cityVal,
          travel_mode: modeVal || undefined,
          travellers: peopleVal,
          dates: datesVal,
          message: msgVal || undefined,
          source_page: PAGE_PATH,
          subject: isCallback
            ? 'New Callback Request from Ayodhya Dharshan Homepage'
            : `New Tour Enquiry (${cityVal}) - Ayodhya Dharshan`
        })
      })
        .then(function(response) {
          return response.json().catch(function() { return { success: false }; })
            .then(function(data) { return { httpOk: response.ok, data: data }; });
        })
        .then(function(res) {
          if (res.httpOk && res.data && res.data.success) {
            try {
              sessionStorage.setItem('ayodhya_yatra_enquiry', JSON.stringify({
                name: nameVal,
                phone: phoneVal,
                city: cityVal,
                people: peopleVal,
                dates: datesVal
              }));
            } catch (_) {}

            if (isCallback) {
              window.ayodhyaTrackCallbackRequest(cityVal, {
                form_id: form.id || 'homepageCallbackForm',
                form_source: 'homepage_callback'
              });
              window.ayodhyaTrackConfirmedLead(cityVal, {
                form_id: form.id || 'homepageCallbackForm',
                form_source: 'homepage_callback'
              });
            } else {
              window.ayodhyaTrackConfirmedLead(cityVal, {
                form_id: form.id || 'cityPackageForm',
                travel_mode: modeVal || 'unspecified'
              });
            }

            form.reset();
            window.location.href = 'thankyou.html';
          } else {
            errBox.textContent = (res.data && res.data.message) || 'Unable to submit your enquiry right now. Please try again or call/WhatsApp +91 92352 22399.';
            errBox.style.display = 'block';
          }
        })
        .catch(function() {
          errBox.textContent = 'Network connection error. Please try again or call/WhatsApp +91 92352 22399.';
          errBox.style.display = 'block';
        })
        .finally(function() {
          if (submitBtn) {
            submitBtn.disabled = false;
            submitBtn.innerHTML = originalHtml;
          }
        });
    });
  }

  function initFormHandlers() {
    trackPackageViewOnce();

    document.querySelectorAll('form').forEach(function(form) {
      // Never allow native GET query parameters with personal info in thankyou.html URLs
      if ((form.getAttribute('method') || '').toUpperCase() === 'GET') {
        form.setAttribute('method', 'POST');
      }

      // form_start is collected automatically once per form by GA4 Enhanced Measurement (em_form) on G-HN8VZ8DYLD.
      // Do NOT fire a duplicate custom form_start event here.

      // Dedicated Web3Forms forms
      if (form.id === 'yatraForm') return;
      if (form.dataset.web3forms === 'true' || form.id === 'homepageCallbackForm') {
        attachWeb3FormsHandler(form);
        return;
      }

      // Legacy blog/inline WhatsApp-only forms
      if (form.dataset.waHandled === '1') return;
      form.addEventListener('submit', function(e) {
        e.preventDefault();

        const nameInput = this.querySelector('[name="name"], [name="fullname"], input[name*="name"], input[type="text"]');
        const phoneInput = this.querySelector('[name="phone"], [name="tel"], input[name*="phone"], input[type="tel"]');
        const dateInput = this.querySelector('[name="date"], [name="dates"], input[name*="date"], input[type="date"]');

        const name = nameInput ? nameInput.value : 'Guest';
        const phone = phoneInput ? phoneInput.value : '';
        const date = dateInput ? dateInput.value : 'Upcoming';
        const pkg = cleanLabel(document.title.split('|')[0].split(':')[0], 'Ayodhya Tour Package');

        const waText = `Hi Ayodhya Dharshan! New Inquiry:\nPackage: ${pkg}\nName: ${name}\nPhone: ${phone}\nTravel Date: ${date}`;
        const waUrl = `https://wa.me/919235222399?text=${encodeURIComponent(waText)}`;

        window.ayodhyaTrackWhatsApp(pkg, 'quick_whatsapp_form');
        window.location.href = waUrl;
      });
    });
  }

  // Track direct WhatsApp & Phone link clicks separately from confirmed enquiries
  document.addEventListener('click', function(e) {
    const anchor = e.target.closest('a');
    if (!anchor) return;
    const href = anchor.getAttribute('href') || anchor.href || '';

    if (href.includes('wa.me') || anchor.classList.contains('whatsapp-float') || anchor.classList.contains('cta-whatsapp')) {
      window.ayodhyaTrackWhatsApp(PAGE_PATH, 'whatsapp_link');
    } else if (href.startsWith('tel:')) {
      trackEvent('phone_click', {
        event_category: 'Phone',
        event_label: PAGE_PATH
      });
    }
  });

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initFormHandlers);
  } else {
    initFormHandlers();
  }
})();
