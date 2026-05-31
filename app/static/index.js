// Live clock for the home page.
function updateDateTime() {
  var el = document.getElementById("datetime");
  if (el) el.textContent = new Date().toLocaleString();
}
setInterval(updateDateTime, 1000);
updateDateTime();
