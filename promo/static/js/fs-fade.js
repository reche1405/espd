class FsFadeCarousel {
  /**
   * @param {HTMLElement} container - Element with class .fs-fade-container
   * @param {Object} options
   * @param {string[]} [options.images=[]] - Initial array of image URLs
   * @param {number} [options.interval=5000] - Time between transitions in ms
   * @param {number} [options.fadeDuration=1000] - Fade duration in ms
   */
  constructor(container, { images = [], interval = 5000, fadeDuration = 1000 } = {}) {
    this.container = container;
    this.images = [...images];
    this.interval = interval;
    this.fadeDuration = fadeDuration;

    this.currentIndex = -1;
    this.activeSlot = 0;
    this.timer = null;

    this.container.classList.add('fs-fade-container');
    this.container.style.setProperty('--fs-fade-duration', `${fadeDuration}ms`);

    // Create two reusable <img> layers so DOM size stays constant regardless of image count
    this.slides = [this._createSlide(), this._createSlide()];
    this.container.append(...this.slides);

    if (this.images.length > 0) {
      this.start();
    }
  }

  _createSlide() {
    const img = document.createElement('img');
    img.className = 'fs-fade-slide';
    img.alt = '';
    img.setAttribute('aria-hidden', 'true');
    return img;
  }

  /**
   * Preloads and decodes an image before showing it to prevent decode flicker
   */
  _preload(src) {
    return new Promise((resolve, reject) => {
      const loader = new Image();
      loader.src = src;
      if (loader.decode) {
        loader.decode().then(() => resolve(src)).catch(() => resolve(src));
      } else {
        loader.onload = () => resolve(src);
        loader.onerror = reject;
      }
    });
  }

  /**
   * Dynamically add one or more newly generated image URLs to the rotation
   */
  addImages(newUrls, { showImmediately = false } = {}) {
    const urls = Array.isArray(newUrls) ? newUrls : [newUrls];
    if (urls.length === 0) return;

    const firstNewIndex = this.images.length;
    this.images.push(...urls);

    if (showImmediately) {
      this.goTo(firstNewIndex);
      this._resetTimer();
    } else if (!this.timer) {
      this.start();
    }
  }

  /**
   * Replace the entire list of images dynamically
   */
  setImages(newUrls) {
    this.images = [...newUrls];
    this.currentIndex = -1;
    if (this.images.length > 0) {
      this.next();
      this._resetTimer();
    } else {
      this.stop();
    }
  }

  async goTo(index) {
    if (this.images.length === 0) return;

    const targetIndex = ((index % this.images.length) + this.images.length) % this.images.length;
    const src = this.images[targetIndex];

    try {
      await this._preload(src);
    } catch {
      // Skip broken image and move to next if available
      if (this.images.length > 1) {
        this.currentIndex = targetIndex;
        return this.next();
      }
      return;
    }

    const outgoingSlide = this.slides[this.activeSlot];
    const incomingSlot = this.activeSlot === 0 ? 1 : 0;
    const incomingSlide = this.slides[incomingSlot];

    // Prepare incoming image at opacity 0 before triggering transition
    incomingSlide.classList.remove('fs-fade-active', 'fs-fade-prev');
    incomingSlide.src = src;

    // Force reflow so browser registers opacity: 0 before fading in
    void incomingSlide.offsetWidth;

    outgoingSlide.classList.remove('fs-fade-active');
    outgoingSlide.classList.add('fs-fade-prev');

    incomingSlide.classList.add('fs-fade-active');

    this.activeSlot = incomingSlot;
    this.currentIndex = targetIndex;
  }

  next() {
    if (this.images.length === 0) return;
    // If only 1 image is present and already shown, no need to re-fade
    if (this.images.length === 1 && this.currentIndex === 0) return;
    this.goTo(this.currentIndex + 1);
  }

  start() {
    if (this.timer || this.images.length === 0) return;
    if (this.currentIndex === -1) {
      this.next();
    }
    this.timer = setInterval(() => this.next(), this.interval);
  }

  stop() {
    clearInterval(this.timer);
    this.timer = null;
  }

  _resetTimer() {
    this.stop();
    this.start();
  }
}