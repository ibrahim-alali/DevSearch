document.addEventListener("DOMContentLoaded", function() {
    // زر رفع الصورة
    document.querySelector('.projectform__file-btn').addEventListener('click', function() {
      document.querySelector('#id_featured_image').click();
    });
  
    // Dropdown للـ Tags
    const dropdown = document.querySelector('.projectform__dropdown');
    const btn = document.querySelector('.projectform__dropdown-btn');
  
    btn.addEventListener('click', () => {
      dropdown.classList.toggle('active');
    });
  });