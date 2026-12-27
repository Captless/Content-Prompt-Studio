// generation.js — Shoot configuration and prompt review (no media generation).

function getSelectedDestination() {
  var r = document.querySelector('input[name="destination"]:checked');
  return r ? r.value : 'socials';
}
function getSelectedVibe() {
  var r = document.querySelector('input[name="vibe"]:checked');
  return r ? r.value : 'indoor';
}
function getSelectedCamera() {
  var r = document.querySelector('input[name="camera_style"]:checked');
  return r ? r.value : 'handheld';
}
function getSelectedLighting() {
  var r = document.querySelector('input[name="lighting"]:checked');
  return r ? r.value : 'warm';
}
function getSelectedTime() {
  var r = document.querySelector('input[name="time_of_day"]:checked');
  return r ? r.value : 'day';
}
function getSelectedTopCategory() {
  var el = document.getElementById('outfit-top');
  return el ? el.value : 'tank';
}
function getSelectedBottomCategory() {
  var el = document.getElementById('outfit-bottom');
  return el ? el.value : 'miniskirt';
}

var OUTFIT_LABELS = {
  // socials
  tank: 'Tank Top', tube: 'Tube Top', oversize_tee: 'Oversize Tee',
  bralette: 'Bralette', bodysuit: 'Bodysuit', cardigan: 'Cardigan',
  hoodie: 'Hoodie', blazer: 'Blazer',
  miniskirt: 'Mini Skirt', cargo_pants: 'Cargo Pants', sweatpants: 'Sweatpants',
  pajama_shorts: 'Pajama Shorts', leggings: 'Leggings', denim_shorts: 'Denim Shorts',
  midi_skirt: 'Midi Skirt', biker_shorts: 'Biker Shorts',
  // fanplace
  bikini_top: 'Bikini Top', lingerie_bralette: 'Lingerie Bralette',
  corset_top: 'Corset Top', sheer_camisole: 'Sheer Camisole', cutout_crop: 'Cut-out Crop',
  bodysuit_sheer: 'Sheer Bodysuit', bodysuit_cutout: 'Cut-out Bodysuit', micro_crop: 'Micro Crop',
  halter_top: 'Halter Top', tube_sexy: 'Tube Top (Sexy)',
  bikini_bottom: 'Bikini Bottom', garter_thighhighs: 'Garter + Thigh Highs',
  hot_pants: 'Hot Pants', sheer_miniskirt: 'Sheer Mini Skirt',
  silk_short_short: 'Silk Short Shorts', legging_sheer: 'Sheer Leggings',
  thighhigh_only: 'Thigh Highs Only', miniskirt_sexy: 'Sexy Mini Skirt',
  short_short_denim: 'Denim Short Shorts',
};

function populateOutfitSelects(destination) {
  var topEl = document.getElementById('outfit-top');
  var bottomEl = document.getElementById('outfit-bottom');
  if (!topEl || !bottomEl) return;

  var topCategories = destination === 'fanplace'
    ? (window.PRESETS && window.PRESETS.top_categories_fanplace)
    : (window.PRESETS && window.PRESETS.top_categories);
  var bottomCategories = destination === 'fanplace'
    ? (window.PRESETS && window.PRESETS.bottom_categories_fanplace)
    : (window.PRESETS && window.PRESETS.bottom_categories);

  // Fallback if presets not yet loaded
  if (!topCategories) {
    topCategories = destination === 'fanplace'
      ? ['bikini_top', 'lingerie_bralette', 'corset_top', 'sheer_camisole', 'cutout_crop', 'bodysuit_sheer', 'bodysuit_cutout', 'micro_crop', 'halter_top', 'tube_sexy']
      : ['tank', 'tube', 'oversize_tee', 'bralette', 'bodysuit', 'cardigan', 'hoodie', 'blazer'];
  }
  if (!bottomCategories) {
    bottomCategories = destination === 'fanplace'
      ? ['bikini_bottom', 'garter_thighhighs', 'hot_pants', 'sheer_miniskirt', 'silk_short_short', 'legging_sheer', 'thighhigh_only', 'miniskirt_sexy', 'short_short_denim']
      : ['miniskirt', 'cargo_pants', 'sweatpants', 'pajama_shorts', 'leggings', 'denim_shorts', 'midi_skirt', 'biker_shorts'];
  }

  topEl.innerHTML = '';
  bottomEl.innerHTML = '';

  topCategories.forEach(function(cat, idx) {
    var opt = document.createElement('option');
    opt.value = cat;
    opt.textContent = OUTFIT_LABELS[cat] || cat;
    if (idx === 0) opt.selected = true;
    topEl.appendChild(opt);
  });

  bottomCategories.forEach(function(cat, idx) {
    var opt = document.createElement('option');
    opt.value = cat;
    opt.textContent = OUTFIT_LABELS[cat] || cat;
    if (idx === 0) opt.selected = true;
    bottomEl.appendChild(opt);
  });
}

function onDestinationChange() {
  populateOutfitSelects(getSelectedDestination());
  schedulePreviewRefresh();
}
function onVibeChange() { schedulePreviewRefresh(); }
function onCameraChange() {
  var camera = getSelectedCamera();
  var vibe = getSelectedVibe();
  var outdoorPill = document.querySelector('input[name="vibe"][value="outdoor"]');
  if (camera === 'mirror' && vibe === 'outdoor') {
    var indoorPill = document.querySelector('input[name="vibe"][value="indoor"]');
    if (indoorPill) indoorPill.checked = true;
  }
  if (outdoorPill) {
    outdoorPill.disabled = (camera === 'mirror');
    var parent = outdoorPill.closest('.pill');
    if (parent) parent.style.opacity = (camera === 'mirror') ? '0.4' : '1';
  }
  schedulePreviewRefresh();
}

var _pendingJobs = null;
var _previewFetching = false;
var _previewDebounce = null;

var _previewQueued = false;
function schedulePreviewRefresh() {
  clearTimeout(_previewDebounce);
  _previewDebounce = setTimeout(async function() {
    if (_previewFetching) { _previewQueued = true; return; }
    await fetchPromptPreview(true);
    if (_previewQueued) { _previewQueued = false; schedulePreviewRefresh(); }
  }, 300);
}

async function fetchPromptPreview(silent) {
  if (_previewFetching) return null;
  _previewFetching = true;
  try {
    var destination = getSelectedDestination();
    var vibe = getSelectedVibe();
    var camera_style = getSelectedCamera();
    var lighting = getSelectedLighting();
    var time_of_day = getSelectedTime();
    var outfit_top = getSelectedTopCategory();
    var outfit_bottom = getSelectedBottomCategory();
    var count = 1;
    var r = await api('/api/prompts/generate', {
      destination: destination,
      vibe: vibe, camera_style: camera_style, lighting: lighting,
      time_of_day: time_of_day, top_category: outfit_top, bottom_category: outfit_bottom,
      count: count
    });
    if (!r || !r.ok) {
      if (!silent) {
        showError('Prompt build failed: ' + ((r && r.error) || 'error'));
      }
      return null;
    }
    _pendingJobs = r.jobs || [];
    var list = document.getElementById('prompt-list');
    if (!list) return _pendingJobs;
    var html = '';
    for (var i = 0; i < _pendingJobs.length; i++) {
      var p = _pendingJobs[i];
      var prompt = p.prompt || '';
      var title = p.title || 'Prompt ' + (i + 1);
      var topLabel = OUTFIT_LABELS[outfit_top] || outfit_top;
      var bottomLabel = OUTFIT_LABELS[outfit_bottom] || outfit_bottom;
      html += '<div class="prompt-item" data-idx="' + i + '">';
      html += '<div class="prompt-meta">';
      html += '<span class="pnum">' + esc(title) + '</span>';
      html += '<span class="optsel">Top: ' + esc(topLabel) + ' · Bottom: ' + esc(bottomLabel) + '</span>';
      html += '</div>';
      html += '<pre>' + esc(prompt) + '</pre>';
      html += '<textarea>' + prompt + '</textarea>';
      html += '</div>';
    }
    list.innerHTML = html;
    var editBtn = document.getElementById('edit-prompts-btn');
    var copyBtn = document.getElementById('copy-prompt-btn');
    var cancelBtn = document.getElementById('cancel-edit-btn');
    if (editBtn) { editBtn.style.display = 'inline-block'; editBtn.textContent = 'Edit'; }
    if (copyBtn) copyBtn.style.display = 'inline-block';
    if (cancelBtn) cancelBtn.style.display = 'none';
    return _pendingJobs;
  } finally {
    _previewFetching = false;
  }
}

function regenerate() {
  schedulePreviewRefresh();
}

function rerollPrompt() {
  cancelEditPrompts();
  schedulePreviewRefresh();
}

// Reroll when clicking an already-selected radio pill.
document.addEventListener('pointerdown', function(e) {
  var input = e.target.closest && e.target.closest('.pill input[type="radio"]');
  if (!input) return;
  input.dataset.wasChecked = input.checked ? '1' : '0';
});
document.addEventListener('click', function(e) {
  var input = e.target.closest && e.target.closest('.pill input[type="radio"]');
  if (!input) return;
  if (input.dataset.wasChecked === '1') {
    // Re-click on selected option => reroll with same settings.
    schedulePreviewRefresh();
  }
});

function _resetPromptList() {
  var list = document.getElementById('prompt-list');
  if (list) list.innerHTML = '<div class="empty-state"><p class="empty-title">No draft yet</p><p class="empty-hint">Adjust the setup to generate a prompt draft.</p></div>';
  var editBtn = document.getElementById('edit-prompts-btn');
  if (editBtn) { editBtn.style.display = 'none'; editBtn.textContent = 'Edit'; }
  var copyBtn = document.getElementById('copy-prompt-btn');
  if (copyBtn) copyBtn.style.display = 'none';
  var cancelBtn = document.getElementById('cancel-edit-btn');
  if (cancelBtn) cancelBtn.style.display = 'none';
}

document.addEventListener('input', function(e) {
  if (e.target && e.target.matches && e.target.matches('.prompt-item textarea')) {
    e.target.style.height = 'auto';
    e.target.style.overflowY = 'hidden';
    e.target.style.height = (e.target.scrollHeight + 2) + 'px';
  }
});

function toggleEditPrompts() {
  var items = document.querySelectorAll('.prompt-item');
  var btn = document.getElementById('edit-prompts-btn');
  var cancelBtn = document.getElementById('cancel-edit-btn');
  var editing = items.length > 0 && items[0].classList.contains('editing');

  if (editing) {
    for (var i = 0; i < items.length; i++) {
      var pre = items[i].querySelector('pre');
      var ta = items[i].querySelector('textarea');
      if (pre && ta) pre.textContent = ta.value;
      if (ta) { ta.style.height = ''; ta.style.overflowY = ''; }
      items[i].classList.remove('editing');
    }
    if (btn) btn.textContent = 'Edit';
    if (cancelBtn) cancelBtn.style.display = 'none';
    return;
  }

  for (var i = 0; i < items.length; i++) {
    var pre = items[i].querySelector('pre');
    var ta = items[i].querySelector('textarea');
    if (pre && ta) {
      ta.value = pre.textContent;
      items[i].classList.add('editing');
      ta.style.height = 'auto';
      ta.style.overflowY = 'hidden';
      ta.style.height = (ta.scrollHeight + 2) + 'px';
    }
  }
  if (btn) btn.textContent = 'Done';
  if (cancelBtn) cancelBtn.style.display = 'inline-block';
}

function cancelEditPrompts() {
  var items = document.querySelectorAll('.prompt-item');
  var btn = document.getElementById('edit-prompts-btn');
  var cancelBtn = document.getElementById('cancel-edit-btn');
  for (var i = 0; i < items.length; i++) {
    var ta = items[i].querySelector('textarea');
    if (ta) { ta.style.height = ''; ta.style.overflowY = ''; }
    items[i].classList.remove('editing');
  }
  if (btn) btn.textContent = 'Edit';
  if (cancelBtn) cancelBtn.style.display = 'none';
}

function cancelGeneration() {
  _resetPromptList();
  _pendingJobs = null;
}

function copyPrompt() {
  var items = document.querySelectorAll('.prompt-item');
  if (!items.length) return;
  var ta = items[0].querySelector('textarea');
  if (!ta) return;
  navigator.clipboard.writeText(ta.value).then(function() {
    showInfo('Prompt copied');
  });
}
