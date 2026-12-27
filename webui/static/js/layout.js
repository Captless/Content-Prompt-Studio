// layout.js — Mode switching (single-mode UI; kept minimal).

var _activeMode = 'configure-shoot';

function switchMode(mode) {
  _activeMode = mode;
  document.querySelectorAll('.mode-view').forEach(function(v) {
    v.hidden = v.id !== 'mode-' + mode;
  });
}
