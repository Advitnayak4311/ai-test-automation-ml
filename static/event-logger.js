// Logs user clicks to Flask backend
document.addEventListener('click', function(e) {
  const data = {
    type: 'click',
    id: e.target.id,
    page: window.location.pathname,
    timestamp: new Date().toISOString()
  };
  fetch('/log', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(data)
  });
});
