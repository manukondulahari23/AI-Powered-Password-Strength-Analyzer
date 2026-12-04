const passwordInput = document.getElementById("password");
const toggleButton = document.getElementById("togglePassword");
const analyseButton = document.getElementById("analyseButton");
const meterFill = document.getElementById("meterFill");
const strengthLabel = document.getElementById("strengthLabel");
const scoreLabel = document.getElementById("scoreLabel");
const feedback = document.getElementById("feedback");

toggleButton.addEventListener("click", () => {
  const showing = passwordInput.type === "text";
  passwordInput.type = showing ? "password" : "text";
  toggleButton.textContent = showing ? "Show" : "Hide";
  toggleButton.setAttribute("aria-label", showing ? "Show password" : "Hide password");
});

analyseButton.addEventListener("click", async () => {
  const password = passwordInput.value;
  if (!password) {
    feedback.innerHTML = "<p>Please enter a password first.</p>";
    passwordInput.focus();
    return;
  }

  analyseButton.disabled = true;
  analyseButton.textContent = "Analysing...";
  try {
    const response = await fetch("/api/analyse", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ password })
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Unable to analyse password.");

    strengthLabel.textContent = result.strength;
    scoreLabel.textContent = `${result.score} / ${result.max_score}`;
    meterFill.style.width = `${(result.score / result.max_score) * 100}%`;
    const colors = ["#e56d7b", "#e58b6d", "#e5bd6d", "#9fc66e", "#57c99b", "#57c99b", "#57c99b"];
    meterFill.style.background = colors[result.score] || colors[0];

    const list = result.tips.map(tip => `<li>${escapeHtml(tip)}</li>`).join("");
    feedback.innerHTML = `<strong>Suggestions</strong><ul>${list}</ul>`;
  } catch (error) {
    feedback.textContent = error.message;
  } finally {
    analyseButton.disabled = false;
    analyseButton.textContent = "Analyse password";
  }
});

function escapeHtml(value) {
  return value.replace(/[&<>"']/g, char => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#039;"
  })[char]);
}
