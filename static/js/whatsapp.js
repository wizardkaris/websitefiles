document.addEventListener('DOMContentLoaded', function () {
  var whatsappFloat = document.getElementById('whatsapp-float');
  if (!whatsappFloat) return;

  var whatsappNumber = whatsappFloat.dataset.number;
  var whatsappMessage = whatsappFloat.dataset.message;

  if (!whatsappNumber) {
    whatsappFloat.classList.add('d-none');
    return;
  }

  whatsappFloat.classList.remove('d-none');
  var url = 'https://wa.me/' + encodeURIComponent(whatsappNumber.replace(/[^0-9]/g, ''));
  if (whatsappMessage) {
    url += '?text=' + encodeURIComponent(whatsappMessage);
  }
  whatsappFloat.href = url;
});
