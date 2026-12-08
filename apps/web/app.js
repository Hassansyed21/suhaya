const dateDialog = document.getElementById("date-dialog");
const reminderDialog = document.getElementById("reminder-dialog");
const lmpInput = document.getElementById("lmp-date");
const eddInput = document.getElementById("confirmed-edd");
const errorNode = document.getElementById("form-error");
const reminderError = document.getElementById("reminder-error");
const dayMs = 86400000;

function parseDate(value) {
  if (!value) return null;
  const parts = value.split("-").map(Number);
  if (parts.length !== 3 || parts.some(Number.isNaN)) return null;
  const date = new Date(Date.UTC(parts[0], parts[1] - 1, parts[2]));
  return date.getUTCFullYear() === parts[0] && date.getUTCMonth() === parts[1] - 1 && date.getUTCDate() === parts[2] ? date : null;
}
function formatDate(date) {
  return new Intl.DateTimeFormat(undefined, { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(date);
}
function daysBetween(a, b) {
  return Math.floor((b.getTime() - a.getTime()) / dayMs);
}
function openDateDialog() {
  errorNode.textContent = "";
  dateDialog.showModal();
}
document.getElementById("open-date-form").addEventListener("click", openDateDialog);
document.getElementById("empty-set-date").addEventListener("click", openDateDialog);
document.getElementById("edit-dates").addEventListener("click", openDateDialog);
document.getElementById("save-dates").addEventListener("click", () => {
  const lmp = parseDate(lmpInput.value);
  const clinicianEdd = parseDate(eddInput.value);
  const today = new Date();
  const todayUtc = new Date(Date.UTC(today.getFullYear(), today.getMonth(), today.getDate()));
  if (!lmp && !clinicianEdd) {
    errorNode.textContent = "Please enter your last period date or the due date provided by your clinician.";
    return;
  }
  if (lmp && lmp > todayUtc) {
    errorNode.textContent = "The last period date cannot be in the future.";
    return;
  }
  if (clinicianEdd && clinicianEdd < todayUtc) {
    errorNode.textContent = "That due date is in the past. Please check the date or update your journey to postpartum.";
    return;
  }
  if (lmp && clinicianEdd && clinicianEdd <= lmp) {
    errorNode.textContent = "The due date should be after the last period date.";
    return;
  }
  let progressDays;
  let dueDate;
  let source;
  if (clinicianEdd) {
    dueDate = clinicianEdd;
    progressDays = 280 - daysBetween(todayUtc, clinicianEdd);
    source = "Using the due date provided by your clinician";
  } else {
    dueDate = new Date(lmp.getTime() + 280 * dayMs);
    progressDays = daysBetween(lmp, todayUtc);
    source = "An estimate based on the last period date you entered";
  }
  if (progressDays < 0) {
    errorNode.textContent = "These dates appear inconsistent. Please check them with your healthcare professional.";
    return;
  }
  renderProgress(progressDays, dueDate, source);
  dateDialog.close();
});
function renderProgress(totalDays, dueDate, source) {
  const weeks = Math.floor(totalDays / 7);
  const days = totalDays % 7;
  const trimester = weeks < 14 ? "First trimester" : weeks < 28 ? "Second trimester" : "Third trimester";
  document.getElementById("journey-empty").classList.add("hidden");
  document.getElementById("journey-progress").classList.remove("hidden");
  document.getElementById("week-number").textContent = weeks;
  document.getElementById("day-label").textContent = days + (days === 1 ? " day along" : " days along");
  document.getElementById("trimester-label").textContent = trimester;
  document.getElementById("due-date-value").textContent = formatDate(dueDate);
  document.getElementById("due-date-source").textContent = source;
  const percent = Math.max(0, Math.min(100, (totalDays / 280) * 100));
  document.getElementById("progress-fill").style.width = percent + "%";
  document.querySelector(".progress-dot").style.left = percent + "%";
  document.getElementById("milestone-list").innerHTML = [
    ["♡", "Your pregnancy timeline", weeks + " weeks and " + days + " days calculated from the dates entered.", "YOUR JOURNEY"],
    ["✿", "Keep your care team close", "Bring questions and concerns to your next antenatal appointment.", "ANYTIME"],
    ["☼", "Your records, together", "Keep reports and notes organised in one private place.", "ANYTIME"]
  ].map((item, index) => '<div class="milestone"><span class="milestone-icon ' + (index === 1 ? "sage" : index === 2 ? "lilac" : "") + '">' + item[0] + '</span><div><strong>' + item[1] + '</strong><p>' + item[2] + '</p></div><span class="milestone-state">' + item[3] + '</span></div>').join("");
}
document.getElementById("add-reminder").addEventListener("click", () => {
  reminderError.textContent = "";
  reminderDialog.showModal();
});
document.getElementById("save-reminder").addEventListener("click", () => {
  const title = document.getElementById("reminder-title").value.trim();
  const date = parseDate(document.getElementById("reminder-date").value);
  const now = new Date();
  const today = new Date(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()));
  if (!title || !date) {
    reminderError.textContent = "Add a reminder title and date to continue.";
    return;
  }
  if (date < today) {
    reminderError.textContent = "Choose today or a future date.";
    return;
  }
  const list = document.querySelector(".reminder-empty");
  list.innerHTML = '<span class="calendar-art">▦</span><strong>' + escapeHtml(title) + '</strong><p>' + formatDate(date) + '</p><button class="outline-button" type="button" id="add-another-reminder">＋ Add another reminder</button>';
  document.getElementById("add-another-reminder").addEventListener("click", () => reminderDialog.showModal());
  reminderDialog.close();
});
function escapeHtml(value) {
  return value.replace(/[&<>"']/g, char => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[char]));
}
document.getElementById("date-form").addEventListener("submit", event => {
  if (event.submitter && event.submitter.value === "cancel") dateDialog.close();
});
document.getElementById("reminder-form").addEventListener("submit", event => {
  if (event.submitter && event.submitter.value === "cancel") reminderDialog.close();
});
