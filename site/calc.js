/* Dig Party Co. — live quote calculator on /book
   Keeps the summary card, the submit button, and the hidden fields that get
   emailed to us all showing the same number the visitor is looking at. */

(function () {
  'use strict';

  var form = document.getElementById('bookingForm');
  if (!form) return;

  var HOURS = { '2hr': '2 hours', '3hr': '3 hours', 'allday': 'Up to 10 hours' };
  var NAMES = { '2hr': 'The Short Shift', '3hr': 'The Full Shift', 'allday': 'All Day' };

  var radios     = form.querySelectorAll('input[name="package"]');
  var dateInput  = document.getElementById('party_date');
  var backupDate = document.getElementById('backup_date');
  var zipInput   = document.getElementById('zip');

  var sPackage = document.getElementById('sPackage');
  var sHours   = document.getElementById('sHours');
  var sDate    = document.getElementById('sDate');
  var sZip     = document.getElementById('sZip');
  var sTotal   = document.getElementById('sTotal');
  var btnTotal = document.getElementById('btnTotal');

  var hiddenLabel = document.getElementById('package_label');
  var hiddenTotal = document.getElementById('quoted_total');

  /* ---- Don't let anyone request a date in the past ---- */
  var today = new Date();
  var iso = today.getFullYear() + '-' +
            String(today.getMonth() + 1).padStart(2, '0') + '-' +
            String(today.getDate()).padStart(2, '0');
  if (dateInput) dateInput.min = iso;
  if (backupDate) backupDate.min = iso;

  /* ---- Preselect from ?pkg= so the pricing cards carry their choice over ---- */
  var wanted = new URLSearchParams(window.location.search).get('pkg');
  var preselected = false;
  if (wanted) {
    for (var i = 0; i < radios.length; i++) {
      if (radios[i].value === wanted) { radios[i].checked = true; preselected = true; break; }
    }
  }
  if (!preselected && radios.length) radios[0].checked = true;

  function selected() {
    for (var i = 0; i < radios.length; i++) if (radios[i].checked) return radios[i];
    return radios[0];
  }

  function formatDate(value) {
    if (!value) return '—';
    var parts = value.split('-');
    if (parts.length !== 3) return '—';
    // Build in local time — `new Date('2026-09-12')` parses as UTC and can slip a day.
    var d = new Date(+parts[0], +parts[1] - 1, +parts[2]);
    if (isNaN(d)) return '—';
    return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
  }

  function render() {
    var pkg = selected();
    if (!pkg) return;

    var price = '$' + Number(pkg.dataset.price).toLocaleString('en-US');

    sPackage.textContent = NAMES[pkg.value] || '—';
    sHours.textContent   = HOURS[pkg.value] || '—';
    sTotal.textContent   = price;
    btnTotal.textContent = price;

    sDate.textContent = formatDate(dateInput && dateInput.value);
    sZip.textContent  = (zipInput && zipInput.value.length === 5) ? zipInput.value : '—';

    hiddenLabel.value = pkg.dataset.label + ' (' + price + ')';
    hiddenTotal.value = price;
  }

  for (var i = 0; i < radios.length; i++) radios[i].addEventListener('change', render);
  if (dateInput) dateInput.addEventListener('change', render);
  if (zipInput)  zipInput.addEventListener('input', render);

  render();

  /* ---- Tell Meta a real lead happened, with the price attached ---- */
  form.addEventListener('submit', function () {
    if (typeof window.fbq === 'function') {
      var pkg = selected();
      window.fbq('track', 'Lead', {
        value: pkg ? Number(pkg.dataset.price) : 0,
        currency: 'USD',
        content_name: pkg ? NAMES[pkg.value] : ''
      });
    }
  });
})();
