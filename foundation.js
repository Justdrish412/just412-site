const canHoverProductPhotos = window.matchMedia('(hover: hover) and (pointer: fine)');

document.querySelectorAll('[data-product-views]').forEach((viewer) => {
  const frame = viewer.querySelector('.drop-image-stage');
  const photoLink = viewer.querySelector('[data-hover-view]');
  const controls = viewer.querySelector('.drop-view-controls');
  const feedback = viewer.querySelector('.drop-view-feedback');
  const errorMessage = viewer.querySelector('.drop-image-error');
  const label = viewer.querySelector('.drop-view-label');
  const images = new Map(Array.from(viewer.querySelectorAll('[data-view-image]'), (image) => [image.dataset.viewImage, image]));
  const buttons = Array.from(viewer.querySelectorAll('[data-view-select]'));
  if (!frame || !photoLink || !controls || !images.has('front') || !images.has('back')) return;

  const labels = {front: viewer.dataset.frontLabel || 'Front', back: viewer.dataset.backLabel || 'Back'};
  const photoName = (view) => ['Front', 'Back'].includes(labels[view]) ? labels[view] + ' photo' : labels[view];
  let selectedView = 'front';
  let hovering = false;

  function updateView() {
    const requestedView = hovering ? 'back' : selectedView;
    const requestedImage = images.get(requestedView);
    const pending = !requestedImage.complete;
    const failed = requestedImage.complete && requestedImage.naturalWidth === 0;
    // Retain the front while the back loads, or if its request fails.
    const displayedView = requestedView === 'back' && (pending || failed) ? 'front' : requestedView;
    const displayedImage = images.get(displayedView);
    frame.dataset.view = displayedView;
    frame.dataset.requestedView = requestedView;
    frame.setAttribute('aria-busy', String(pending));
    label.textContent = labels[displayedView];

    images.forEach((image, view) => {
      image.setAttribute('aria-hidden', String(view !== displayedView));
      image.classList.toggle('is-unavailable', image.complete && image.naturalWidth === 0);
    });
    buttons.forEach((button) => button.setAttribute('aria-pressed', String(button.dataset.viewSelect === displayedView)));
    errorMessage.hidden = !(displayedImage.complete && displayedImage.naturalWidth === 0);

    let message = '';
    if (requestedView === 'back' && pending) message = `Loading ${photoName('back').toLowerCase()}…`;
    if (requestedView === 'back' && failed) {
      message = displayedImage.naturalWidth > 0
        ? `${photoName('back')} unavailable. Showing ${photoName('front').toLowerCase()}.`
        : `${photoName('back')} unavailable. View product photos in the Just412 Store.`;
    }
    feedback.textContent = message;
    feedback.hidden = !message;
  }

  images.forEach((image) => {
    image.addEventListener('load', updateView);
    image.addEventListener('error', updateView);
  });

  photoLink.addEventListener('pointerenter', (event) => {
    if (!canHoverProductPhotos.matches || event.pointerType === 'touch') return;
    hovering = true;
    images.get('back').loading = 'eager';
    updateView();
  });
  photoLink.addEventListener('pointerleave', () => {
    hovering = false;
    updateView();
  });

  buttons.forEach((button, index) => {
    button.addEventListener('click', () => {
      selectedView = button.dataset.viewSelect;
      hovering = false;
      images.get(selectedView).loading = 'eager';
      updateView();
    });
    button.addEventListener('keydown', (event) => {
      if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
      event.preventDefault();
      const nextIndex = event.key === 'Home' ? 0 : event.key === 'End' ? buttons.length - 1
        : (index + (event.key === 'ArrowRight' ? 1 : -1) + buttons.length) % buttons.length;
      buttons[nextIndex].focus();
      buttons[nextIndex].click();
    });
  });

  canHoverProductPhotos.addEventListener('change', () => {
    hovering = false;
    updateView();
  });
  controls.hidden = false;
  updateView();
});
