// init.js — app boot. Load last.

document.addEventListener('DOMContentLoaded', function() {
  try {
    setLive('live', 'Ready');

    // Load presets + populate outfit selects by destination
    (function() {
      populateOutfitSelects(getSelectedDestination());
      api('/api/presets').then(function(data) {
        if (data) {
          window.PRESETS = data;
          populateOutfitSelects(getSelectedDestination());
        }
      }).catch(function(e) {
        console.error('presets load error:', e);
      });
      // Initial live preview load
      fetchPromptPreview(true);
    })();


  } catch(e) {
    console.error('init error:', e);
  }
});
