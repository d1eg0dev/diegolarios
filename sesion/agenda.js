/* ==========================================================
   CONFIGURACIÓN DEL CALENDARIO — edita solo esta línea
   ==========================================================
   Pega aquí el link de tu agenda de citas de Google Calendar
   ("Appointment schedule" → Compartir → "Link a la página de reservas").
   Se ve así: https://calendar.google.com/calendar/appointments/schedules/AcZssZ...
   Mientras esté vacío, las páginas muestran un botón de WhatsApp.
*/
window.AGENDA = {
  sesion: 'https://calendar.google.com/calendar/appointments/schedules/AcZssZ1A9Y4TgaHmjn1OiTFuIGFTBfuIMFmCTZOCIjSKjQNGjUT-7TefVdMRWIfApewAKRaUOF7pVv_P',  // Sesión 1:1 · 60 min
  whatsapp: 'https://wa.link/al6913'
};

/* No hace falta editar nada debajo de esta línea. */
(function () {
  function init() {
    var url = (window.AGENDA.sesion || '').trim();
    var frame = document.getElementById('cal');
    var fallback = document.getElementById('cal-fallback');
    var open = document.querySelectorAll('[data-cal-open]');
    if (url) {
      var embed = url + (url.indexOf('?') > -1 ? '&' : '?') + 'gv=true';
      if (frame) { frame.src = embed; frame.hidden = false; frame.parentElement.hidden = false; }
      if (fallback) fallback.hidden = true;
      open.forEach(function (a) { a.href = url; });
    } else {
      if (frame) { frame.hidden = true; frame.parentElement.hidden = true; }
      if (fallback) fallback.hidden = false;
      open.forEach(function (a) { a.href = window.AGENDA.whatsapp; });
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
