(function () {
  'use strict';

  function CustomSelect(el) {
    this.el         = el;
    this.trigger    = el.querySelector('.cs-trigger');
    this.valueEl    = el.querySelector('.cs-value');
    this.dropdown   = el.querySelector('.cs-dropdown');
    this.options    = Array.from(el.querySelectorAll('.cs-option'));
    this.hidden     = el.querySelector('input[type="hidden"]');
    this.focusedIdx = -1;
    this._bind();
    this._initValue();
  }

  // On page load (e.g. after validation error), restore display from hidden input value.
  CustomSelect.prototype._initValue = function () {
    var val = this.hidden ? this.hidden.value : '';
    if (!val) return;
    var self = this;
    var opt = this.options.find(function (o) { return o.dataset.value === val; });
    if (opt) self._apply(opt, false);
  };

  CustomSelect.prototype._isOpen = function () {
    return this.trigger.getAttribute('aria-expanded') === 'true';
  };

  CustomSelect.prototype._open = function () {
    this.trigger.setAttribute('aria-expanded', 'true');
    this.dropdown.removeAttribute('hidden');
    // focus the currently selected option, or first
    this.focusedIdx = this.options.findIndex(function (o) {
      return o.getAttribute('aria-selected') === 'true';
    });
    if (this.focusedIdx < 0) this.focusedIdx = 0;
    this._setFocused(this.focusedIdx);
  };

  CustomSelect.prototype._close = function () {
    this.trigger.setAttribute('aria-expanded', 'false');
    this.dropdown.setAttribute('hidden', '');
    this.options.forEach(function (o) { o.classList.remove('cs-option--focused'); });
  };

  CustomSelect.prototype._apply = function (option, andClose) {
    var val = option.dataset.value;
    if (this.hidden) this.hidden.value = val;
    this.options.forEach(function (o) { o.setAttribute('aria-selected', 'false'); });
    option.setAttribute('aria-selected', 'true');
    this.valueEl.textContent = option.textContent.trim();
    if (val === '') {
      this.valueEl.classList.add('placeholder');
    } else {
      this.valueEl.classList.remove('placeholder');
    }
    if (andClose !== false) this._close();
  };

  CustomSelect.prototype._setFocused = function (idx) {
    this.options.forEach(function (o) { o.classList.remove('cs-option--focused'); });
    if (this.options[idx]) {
      this.options[idx].classList.add('cs-option--focused');
      this.options[idx].scrollIntoView({ block: 'nearest' });
    }
  };

  CustomSelect.prototype._bind = function () {
    var self = this;

    this.trigger.addEventListener('click', function (e) {
      e.stopPropagation();
      self._isOpen() ? self._close() : self._open();
    });

    this.trigger.addEventListener('keydown', function (e) {
      switch (e.key) {
        case 'Enter':
        case ' ':
          e.preventDefault();
          if (self._isOpen()) {
            // select focused option
            if (self.focusedIdx >= 0) self._apply(self.options[self.focusedIdx]);
            else self._close();
          } else {
            self._open();
          }
          break;
        case 'Escape':
          self._close();
          break;
        case 'ArrowDown':
          e.preventDefault();
          if (!self._isOpen()) { self._open(); break; }
          self.focusedIdx = Math.min(self.focusedIdx + 1, self.options.length - 1);
          self._setFocused(self.focusedIdx);
          break;
        case 'ArrowUp':
          e.preventDefault();
          if (!self._isOpen()) { self._open(); break; }
          self.focusedIdx = Math.max(self.focusedIdx - 1, 0);
          self._setFocused(self.focusedIdx);
          break;
        case 'Tab':
          if (self._isOpen()) self._close();
          break;
      }
    });

    this.options.forEach(function (option, idx) {
      option.addEventListener('click', function (e) {
        e.stopPropagation();
        self._apply(option);
        self.trigger.focus();
      });
      option.addEventListener('mousemove', function () {
        if (self.focusedIdx !== idx) {
          self.focusedIdx = idx;
          self._setFocused(idx);
        }
      });
    });

    // Click outside closes
    document.addEventListener('click', function (e) {
      if (!self.el.contains(e.target) && self._isOpen()) {
        self._close();
      }
    });
  };

  function init() {
    document.querySelectorAll('.custom-select').forEach(function (el) {
      if (!el._csInstance) {
        el._csInstance = new CustomSelect(el);
      }
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
