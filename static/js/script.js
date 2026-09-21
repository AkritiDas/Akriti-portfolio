/**
 * Akriti Das - Portfolio Interactive JavaScript Logic
 * Simple, robust, beginner-friendly code.
 */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Theme Toggle Logic (Dark/Light mode)
  const themeToggleBtn = document.getElementById('theme-toggle-btn');
  const themeIcon = document.getElementById('theme-icon');
  
  // Set Navy Blue Dark theme as default
  const savedTheme = localStorage.getItem('akriti_portfolio_theme') || 'dark';
  document.documentElement.setAttribute('data-theme', savedTheme);
  if (themeIcon) themeIcon.className = (savedTheme === 'dark') ? 'fas fa-sun' : 'fas fa-moon';

  if (themeToggleBtn) {
    themeToggleBtn.addEventListener('click', () => {
      const currentTheme = document.documentElement.getAttribute('data-theme');
      if (currentTheme === 'dark') {
        document.documentElement.setAttribute('data-theme', 'light');
        localStorage.setItem('akriti_portfolio_theme', 'light');
        if (themeIcon) themeIcon.className = 'fas fa-moon';
      } else {
        document.documentElement.setAttribute('data-theme', 'dark');
        localStorage.setItem('akriti_portfolio_theme', 'dark');
        if (themeIcon) themeIcon.className = 'fas fa-sun';
      }
    });
  }

  // 2. Mobile Drawer Navigation Toggle
  const mobileToggleBtn = document.getElementById('mobile-toggle');
  const navMenu = document.getElementById('nav-menu');

  if (mobileToggleBtn && navMenu) {
    mobileToggleBtn.addEventListener('click', () => {
      navMenu.classList.toggle('active');
      const icon = mobileToggleBtn.querySelector('i');
      if (icon) {
        icon.className = navMenu.classList.contains('active') ? 'fas fa-times' : 'fas fa-bars';
      }
    });

    // Close menu when clicking nav link
    const navLinks = navMenu.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
      link.addEventListener('click', () => {
        navMenu.classList.remove('active');
        const icon = mobileToggleBtn.querySelector('i');
        if (icon) icon.className = 'fas fa-bars';
      });
    });
  }

  // 3. Scroll Active Link Highlight
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav-link');

  const highlightNavOnScroll = () => {
    const scrollY = window.pageYOffset;
    sections.forEach(current => {
      const sectionHeight = current.offsetHeight;
      const sectionTop = current.offsetTop - 100;
      const sectionId = current.getAttribute('id');
      const matchingLink = document.querySelector(`.nav-link[href*="${sectionId}"]`);

      if (scrollY > sectionTop && scrollY <= sectionTop + sectionHeight) {
        navLinks.forEach(link => link.classList.remove('active'));
        if (matchingLink) matchingLink.classList.add('active');
      }
    });
  };

  window.addEventListener('scroll', highlightNavOnScroll);

  // 4. Project Filtering Functionality
  const filterBtns = document.querySelectorAll('.filter-btn');
  const projectCards = document.querySelectorAll('.project-card');

  if (filterBtns.length > 0 && projectCards.length > 0) {
    filterBtns.forEach(btn => {
      btn.addEventListener('click', () => {
        // Remove active class from all buttons
        filterBtns.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');

        const filterValue = btn.getAttribute('data-filter');

        projectCards.forEach(card => {
          const category = card.getAttribute('data-category');
          if (filterValue === 'all' || category === filterValue) {
            card.style.display = 'flex';
            card.style.animation = 'fadeIn 0.4s ease';
          } else {
            card.style.display = 'none';
          }
        });
      });
    });
  }

  // 5. AJAX Contact Form Submission
  const contactForm = document.getElementById('portfolio-contact-form');
  const formSubmitBtn = document.getElementById('form-submit-btn');

  if (contactForm) {
    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();

      if (formSubmitBtn) {
        formSubmitBtn.disabled = true;
        formSubmitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Sending...';
      }

      const formData = new FormData(contactForm);
      const data = Object.fromEntries(formData.entries());

      try {
        const response = await fetch('/contact', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'X-Requested-With': 'XMLHttpRequest'
          },
          body: JSON.stringify(data)
        });

        const result = await response.json();

        if (response.ok && result.status === 'success') {
          showToast(result.message, 'success');
          contactForm.reset();
        } else {
          showToast(result.message || 'Validation error. Please check your inputs.', 'danger');
        }
      } catch (err) {
        console.error('Contact form submission error:', err);
        showToast('Network error while sending message. Please try again.', 'danger');
      } finally {
        if (formSubmitBtn) {
          formSubmitBtn.disabled = false;
          formSubmitBtn.innerHTML = '<i class="fas fa-paper-plane"></i> Send Message';
        }
      }
    });
  }

  // 6. Interactive Click-to-Upload Profile Photo Logic
  const clickableAvatar = document.getElementById('profile-avatar-clickable');
  const photoFileInput = document.getElementById('profile-photo-input');

  if (clickableAvatar && photoFileInput) {
    clickableAvatar.addEventListener('click', () => {
      photoFileInput.click();
    });

    photoFileInput.addEventListener('change', async () => {
      if (photoFileInput.files.length === 0) return;

      const file = photoFileInput.files[0];
      const formData = new FormData();
      formData.append('profile_image', file);

      showToast('Uploading new photo...', 'info');

      try {
        const response = await fetch('/upload-profile-image', {
          method: 'POST',
          body: formData
        });

        const result = await response.json();

        if (response.ok && result.status === 'success') {
          showToast(result.message, 'success');

          // Update avatar image live with cache bust timestamp
          let imgElem = document.getElementById('profile-avatar-img');
          const cacheBustUrl = `/static/images/profile.jpg?t=${Date.now()}`;

          if (imgElem) {
            imgElem.src = cacheBustUrl;
          } else {
            // Replace fallback initial container with new image
            const fallbackContainer = document.getElementById('profile-initials-fallback');
            if (fallbackContainer) {
              const newImg = document.createElement('img');
              newImg.src = cacheBustUrl;
              newImg.alt = 'Akriti Das Photograph';
              newImg.className = 'profile-avatar-img';
              newImg.id = 'profile-avatar-img';
              fallbackContainer.replaceWith(newImg);
            }
          }
        } else {
          showToast(result.message || 'Failed to upload photo.', 'danger');
        }
      } catch (err) {
        console.error('Photo upload error:', err);
        showToast('Network error while uploading photo. Please try again.', 'danger');
      }
    });
  }

  // 7. Toast Notification Helper
  function showToast(message, type = 'info') {
    let container = document.getElementById('toast-container');
    if (!container) {
      container = document.createElement('div');
      container.id = 'toast-container';
      container.className = 'toast-container';
      document.body.appendChild(container);
    }

    const toast = document.createElement('div');
    toast.className = `toast-alert toast-${type}`;

    let iconClass = 'fa-info-circle';
    if (type === 'success') iconClass = 'fa-check-circle';
    if (type === 'danger') iconClass = 'fa-exclamation-circle';

    toast.innerHTML = `<i class="fas ${iconClass}"></i> <span>${message}</span>`;
    container.appendChild(toast);

    setTimeout(() => {
      toast.style.opacity = '0';
      toast.style.transform = 'translateX(100%)';
      toast.style.transition = 'all 0.3s ease';
      setTimeout(() => toast.remove(), 300);
    }, 4500);
  }
});
