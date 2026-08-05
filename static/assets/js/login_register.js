<script>
  function togglePassword() {
    const input = document.getElementById('id_password');
    const btn = document.querySelector('.input-toggle');
    if (!input || !btn) return;
    const isHidden = input.type === 'password';
    input.type = isHidden ? 'text' : 'password';
    btn.textContent = isHidden ? '🙈' : '👁️';
  }
</script>