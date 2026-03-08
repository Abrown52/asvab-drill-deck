const QUESTIONS = {
  ar: {
    title: "Arithmetic Reasoning",
    note: "Word problems and practical math",
    items: [
      {
        q: "A truck travels 180 miles in 3 hours. At this rate, how far will it travel in 5 hours?",
        choices: ["240 miles", "280 miles", "300 miles", "320 miles"],
        answer: 2,
        explain: "Rate is 60 miles per hour. In 5 hours: 60 x 5 = 300."
      },
      {
        q: "A jacket is marked down from $80 to $60. What is the percent decrease?",
        choices: ["20%", "25%", "30%", "35%"],
        answer: 1,
        explain: "Decrease is $20. 20/80 = 0.25 = 25%."
      },
      {
        q: "If 6 workers finish a task in 10 days, how many days for 3 workers at same pace?",
        choices: ["12", "15", "18", "20"],
        answer: 3,
        explain: "Half as many workers takes twice as long: 20 days."
      },
      {
        q: "A recipe needs 2.5 cups of flour per batch. How much for 4 batches?",
        choices: ["8 cups", "9 cups", "10 cups", "11 cups"],
        answer: 2,
        explain: "2.5 x 4 = 10 cups."
      },
      {
        q: "A phone bill is $42 plus 8% tax. What is total bill?",
        choices: ["$44.36", "$45.12", "$45.36", "$46.20"],
        answer: 2,
        explain: "Tax is 42 x 0.08 = 3.36, total is 45.36."
      },
      {
        q: "You buy 3 boxes of bolts, 24 bolts each. You use 37 bolts. How many remain?",
        choices: ["29", "31", "35", "41"],
        answer: 2,
        explain: "Total bolts 72, minus 37 = 35."
      },
      {
        q: "A car uses 12 gallons to go 288 miles. What is mileage?",
        choices: ["18 mpg", "22 mpg", "24 mpg", "26 mpg"],
        answer: 2,
        explain: "288 / 12 = 24 mpg."
      },
      {
        q: "A worker earns $18/hour for 40 hours and overtime at 1.5x for 5 hours. Gross pay?",
        choices: ["$810", "$855", "$900", "$945"],
        answer: 1,
        explain: "Regular 720. Overtime 27 x 5 = 135. Total 855."
      },
      {
        q: "If a 50-lb bag is 20% full, how many pounds are in it?",
        choices: ["8", "10", "12", "15"],
        answer: 1,
        explain: "20% of 50 is 10."
      },
      {
        q: "A project budget of $2,400 is split equally across 6 teams. Each gets:",
        choices: ["$300", "$350", "$400", "$450"],
        answer: 2,
        explain: "2400 / 6 = 400."
      }
    ]
  },
  mk: {
    title: "Math Knowledge",
    note: "Algebra and geometry basics",
    items: [
      {
        q: "Solve: 3x + 7 = 22",
        choices: ["x = 3", "x = 4", "x = 5", "x = 6"],
        answer: 2,
        explain: "3x = 15, so x = 5."
      },
      {
        q: "Area of a rectangle 9 by 12 is:",
        choices: ["96", "102", "108", "116"],
        answer: 2,
        explain: "Area = length x width = 108."
      },
      {
        q: "Simplify: (x^2)(x^3)",
        choices: ["x^5", "x^6", "2x^5", "x^9"],
        answer: 0,
        explain: "Add exponents for same base: 2 + 3 = 5."
      },
      {
        q: "If y/4 = 9, then y =",
        choices: ["13", "27", "32", "36"],
        answer: 3,
        explain: "Multiply both sides by 4: y = 36."
      },
      {
        q: "A triangle has angles 40 degrees and 65 degrees. Third angle is:",
        choices: ["55 degrees", "65 degrees", "75 degrees", "85 degrees"],
        answer: 2,
        explain: "Triangle angles sum to 180: 180 - 105 = 75."
      },
      {
        q: "Solve: 5(2 + x) = 35",
        choices: ["x = 3", "x = 5", "x = 7", "x = 9"],
        answer: 1,
        explain: "2 + x = 7, so x = 5."
      },
      {
        q: "Perimeter of square with side 11 is:",
        choices: ["22", "33", "44", "121"],
        answer: 2,
        explain: "Perimeter = 4 x side = 44."
      },
      {
        q: "What is 30% of 250?",
        choices: ["65", "70", "75", "80"],
        answer: 2,
        explain: "0.30 x 250 = 75."
      },
      {
        q: "If x - 9 = 14, x =",
        choices: ["5", "19", "23", "126"],
        answer: 2,
        explain: "Add 9 to both sides: x = 23."
      },
      {
        q: "Volume of a box 2 x 3 x 5 is:",
        choices: ["10", "20", "25", "30"],
        answer: 3,
        explain: "Multiply dimensions: 2 x 3 x 5 = 30."
      }
    ]
  },
  wk: {
    title: "Word Knowledge",
    note: "Vocabulary and synonyms",
    items: [
      {
        q: "Closest meaning of 'abundant':",
        choices: ["scarce", "plentiful", "fragile", "costly"],
        answer: 1,
        explain: "Abundant means existing in large quantity."
      },
      {
        q: "Opposite of 'hostile':",
        choices: ["friendly", "angry", "tense", "violent"],
        answer: 0,
        explain: "Hostile contrasts with friendly."
      },
      {
        q: "Closest meaning of 'brief':",
        choices: ["short", "unclear", "difficult", "empty"],
        answer: 0,
        explain: "Brief means short in duration or length."
      },
      {
        q: "'Reluctant' most nearly means:",
        choices: ["eager", "unwilling", "certain", "noisy"],
        answer: 1,
        explain: "Reluctant means hesitant or unwilling."
      },
      {
        q: "Closest meaning of 'maintain':",
        choices: ["destroy", "neglect", "preserve", "delay"],
        answer: 2,
        explain: "Maintain means keep in existing state."
      },
      {
        q: "Opposite of 'expand':",
        choices: ["extend", "contract", "improve", "launch"],
        answer: 1,
        explain: "Expand is to grow; contract is to shrink."
      },
      {
        q: "Closest meaning of 'vital':",
        choices: ["optional", "essential", "ordinary", "minor"],
        answer: 1,
        explain: "Vital means absolutely necessary."
      },
      {
        q: "Opposite of 'ancient':",
        choices: ["historic", "modern", "aged", "timeless"],
        answer: 1,
        explain: "Ancient contrasts with modern."
      },
      {
        q: "Closest meaning of 'aid':",
        choices: ["assist", "ignore", "hinder", "argue"],
        answer: 0,
        explain: "Aid means to help or assist."
      },
      {
        q: "Closest meaning of 'hazard':",
        choices: ["reward", "chance", "risk", "tool"],
        answer: 2,
        explain: "Hazard means danger or risk."
      }
    ]
  },
  pc: {
    title: "Paragraph Comprehension",
    note: "Short reading passages",
    items: [
      {
        q: "Passage: 'The mechanic inspected the brake line before replacing the worn pads.' Why inspect first?",
        choices: ["To paint the brake line", "To identify the cause of wear", "To increase tire pressure", "To reduce fuel use"],
        answer: 1,
        explain: "Inspection helps diagnose the issue before repair."
      },
      {
        q: "Passage: 'The team delayed launch because crosswinds exceeded safety limits.' Why delay?",
        choices: ["Equipment was missing", "The team changed goals", "Conditions were unsafe", "The launch site was closed"],
        answer: 2,
        explain: "The stated reason is safety due to high crosswinds."
      },
      {
        q: "Passage: 'Although sales dropped in January, lower costs kept profits stable.' Which is true?",
        choices: ["Costs increased", "Profits collapsed", "Sales rose", "Profits stayed level"],
        answer: 3,
        explain: "The sentence says profits remained stable."
      },
      {
        q: "Passage: 'Maya reviewed the map twice, then chose the shorter route to save fuel.' Main reason for route choice?",
        choices: ["Avoid traffic laws", "Save fuel", "Find restaurants", "Test the map"],
        answer: 1,
        explain: "The passage explicitly states she wanted to save fuel."
      },
      {
        q: "Passage: 'The instructor repeated the procedure until each trainee completed it correctly.' Purpose of repeating?",
        choices: ["Shorten training", "Ensure mastery", "Reduce staffing", "Replace equipment"],
        answer: 1,
        explain: "Repeating until correct indicates mastery."
      },
      {
        q: "Passage: 'Because inventory arrived early, the store opened the new aisle ahead of schedule.' Result?",
        choices: ["Opening was delayed", "Aisle opened earlier", "Inventory was returned", "Store reduced hours"],
        answer: 1,
        explain: "Early arrival allowed earlier opening."
      },
      {
        q: "Passage: 'The battery was charged overnight, but the engine still failed to start.' Best inference?",
        choices: ["Battery is definitely bad", "A different issue may exist", "Fuel tank is full", "Engine started later"],
        answer: 1,
        explain: "Charging did not solve it, suggesting another problem."
      },
      {
        q: "Passage: 'Nina organized files by date so the latest records could be found quickly.' Why by date?",
        choices: ["To improve appearance", "To reduce file size", "To find recent records fast", "To lock files"],
        answer: 2,
        explain: "The passage states quick access to latest records."
      },
      {
        q: "Passage: 'When the alarm sounded, workers followed the marked exits without running.' Which safety behavior is shown?",
        choices: ["Ignoring protocol", "Panic response", "Orderly evacuation", "Equipment repair"],
        answer: 2,
        explain: "Following marked exits calmly is orderly evacuation."
      },
      {
        q: "Passage: 'The report compares two engines and concludes model B is quieter at idle.' Which statement matches?",
        choices: ["Model A is quieter at idle", "Model B is quieter at idle", "Both are equally loud", "No conclusion was made"],
        answer: 1,
        explain: "The conclusion directly states model B is quieter."
      }
    ]
  }
};

const DRILL_SIZE = 8;

const authCard = document.getElementById("authCard");
const appContent = document.getElementById("appContent");
const authUsername = document.getElementById("authUsername");
const authPassword = document.getElementById("authPassword");
const registerBtn = document.getElementById("registerBtn");
const loginBtn = document.getElementById("loginBtn");
const logoutBtn = document.getElementById("logoutBtn");
const authMessage = document.getElementById("authMessage");
const userBar = document.getElementById("userBar");
const currentUser = document.getElementById("currentUser");

const sectionButtons = document.getElementById("sectionButtons");
const startBtn = document.getElementById("startBtn");
const setupCard = document.getElementById("setupCard");
const quizCard = document.getElementById("quizCard");
const resultCard = document.getElementById("resultCard");
const sectionLabel = document.getElementById("sectionLabel");
const questionCounter = document.getElementById("questionCounter");
const timerEl = document.getElementById("timer");
const questionText = document.getElementById("questionText");
const choicesWrap = document.getElementById("choices");
const feedback = document.getElementById("feedback");
const nextBtn = document.getElementById("nextBtn");
const scoreLine = document.getElementById("scoreLine");
const timeLine = document.getElementById("timeLine");
const gradeLine = document.getElementById("gradeLine");
const retryBtn = document.getElementById("retryBtn");
const homeBtn = document.getElementById("homeBtn");
const attemptCount = document.getElementById("attemptCount");
const avgScore = document.getElementById("avgScore");
const historyList = document.getElementById("historyList");

let selectedSection = null;
let drill = [];
let index = 0;
let score = 0;
let answered = false;
let timer = null;
let elapsed = 0;
let historyData = [];

function shuffle(array) {
  const copy = [...array];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

function buildProgressiveDrill(items, size) {
  if (!Array.isArray(items) || !items.length) return [];

  // Use source order as a rough difficulty curve: early=easier, later=harder.
  const total = items.length;
  const band = Math.max(1, Math.floor(total / 3));
  const easy = items.slice(0, band);
  const medium = items.slice(band, Math.min(total, band * 2));
  const hard = items.slice(Math.min(total, band * 2));

  const planEasy = Math.max(1, Math.floor(size * 0.375));
  const planMedium = Math.max(1, Math.floor(size * 0.375));
  const planHard = Math.max(1, size - planEasy - planMedium);

  const picked = [
    ...shuffle(easy).slice(0, planEasy).map((q) => ({ ...q, level: 1 })),
    ...shuffle(medium).slice(0, planMedium).map((q) => ({ ...q, level: 2 })),
    ...shuffle(hard).slice(0, planHard).map((q) => ({ ...q, level: 3 }))
  ];

  if (picked.length < size) {
    const used = new Set(picked.map((q) => q.q));
    const filler = shuffle(items)
      .filter((q) => !used.has(q.q))
      .slice(0, size - picked.length)
      .map((q, idx) => ({ ...q, level: idx < 1 ? 2 : 3 }));
    picked.push(...filler);
  }

  // Keep progression, but randomize inside each level.
  return [
    ...shuffle(picked.filter((q) => q.level === 1)),
    ...shuffle(picked.filter((q) => q.level === 2)),
    ...shuffle(picked.filter((q) => q.level === 3))
  ].slice(0, size);
}

async function api(path, options = {}) {
  let response;
  try {
    response = await fetch(path, {
      method: options.method || "GET",
      headers: {
        "Content-Type": "application/json",
        ...(options.headers || {})
      },
      body: options.body ? JSON.stringify(options.body) : undefined
    });
  } catch {
    throw new Error("Cannot reach backend. Run python3 iosapp.py and open http://127.0.0.1:8000");
  }

  let data = {};
  let rawText = "";
  try {
    rawText = await response.text();
    data = rawText ? JSON.parse(rawText) : {};
  } catch {
    data = {};
  }

  if (!response.ok) {
    if (data.error) throw new Error(data.error);
    if (response.status === 404 || response.status === 405 || response.status === 501) {
      throw new Error("Backend route missing. Stop server, run python3 iosapp.py again, then reload.");
    }
    throw new Error(`Request failed (${response.status})`);
  }
  return data;
}

function setAuthMessage(message, isError = false) {
  authMessage.textContent = message;
  authMessage.style.color = isError ? "var(--danger)" : "var(--muted)";
}

function setSignedIn(username) {
  currentUser.textContent = username;
  userBar.classList.remove("hidden");
  authCard.classList.add("hidden");
  appContent.classList.remove("hidden");
}

function setSignedOut() {
  userBar.classList.add("hidden");
  authCard.classList.remove("hidden");
  appContent.classList.add("hidden");
  historyData = [];
  updateHistoryUI();
}

async function refreshSession() {
  try {
    const me = await api("/api/me");
    if (me.authenticated && me.username) {
      setSignedIn(me.username);
      await loadHistory();
      return;
    }
  } catch {
    setAuthMessage("Backend offline. Start server with python3 iosapp.py, then reload.", true);
  }
  setSignedOut();
}

async function loadHistory() {
  try {
    const data = await api("/api/history");
    historyData = Array.isArray(data.history) ? data.history : [];
    updateHistoryUI();
  } catch {
    historyData = [];
    updateHistoryUI();
  }
}

async function saveHistory(entry) {
  try {
    await api("/api/history", { method: "POST", body: entry });
    await loadHistory();
  } catch {
    // Ignore write failures for local practice flow.
  }
}

function updateHistoryUI() {
  attemptCount.textContent = String(historyData.length);

  const average = historyData.length
    ? Math.round(historyData.reduce((sum, item) => sum + Number(item.percent || 0), 0) / historyData.length)
    : 0;
  avgScore.textContent = `${average}%`;

  historyList.innerHTML = "";
  if (!historyData.length) {
    const li = document.createElement("li");
    li.textContent = "No attempts yet.";
    historyList.append(li);
    return;
  }

  historyData.slice(0, 8).forEach((item) => {
    const li = document.createElement("li");
    li.textContent = `${item.section} - ${item.score}/${DRILL_SIZE} (${item.percent}%) - ${item.time}`;
    historyList.append(li);
  });
}

function sectionChips() {
  Object.entries(QUESTIONS).forEach(([key, section]) => {
    const btn = document.createElement("button");
    btn.className = "section-btn";
    btn.type = "button";
    btn.innerHTML = `<strong>${section.title}</strong><small>${section.note}</small>`;
    btn.addEventListener("click", () => {
      selectedSection = key;
      document.querySelectorAll(".section-btn").forEach((node) => node.classList.remove("active"));
      btn.classList.add("active");
      startBtn.disabled = false;
    });
    sectionButtons.append(btn);
  });
}

function showTime(seconds) {
  const m = String(Math.floor(seconds / 60)).padStart(2, "0");
  const s = String(seconds % 60).padStart(2, "0");
  return `${m}:${s}`;
}

function startTimer() {
  elapsed = 0;
  timerEl.textContent = showTime(elapsed);
  clearInterval(timer);
  timer = setInterval(() => {
    elapsed += 1;
    timerEl.textContent = showTime(elapsed);
  }, 1000);
}

function stopTimer() {
  clearInterval(timer);
  timer = null;
}

function startDrill() {
  if (!selectedSection) return;

  const section = QUESTIONS[selectedSection];
  drill = buildProgressiveDrill(section.items, DRILL_SIZE);
  index = 0;
  score = 0;
  answered = false;

  sectionLabel.textContent = section.title;
  setupCard.classList.add("hidden");
  resultCard.classList.add("hidden");
  quizCard.classList.remove("hidden");

  startTimer();
  renderQuestion();
}

function renderQuestion() {
  answered = false;
  nextBtn.disabled = true;
  feedback.textContent = "";

  const current = drill[index];
  questionCounter.textContent = `${index + 1} / ${DRILL_SIZE}`;
  questionText.textContent = current.q;
  choicesWrap.innerHTML = "";

  current.choices.forEach((choice, i) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "choice";
    btn.textContent = choice;
    btn.addEventListener("click", () => chooseAnswer(i));
    choicesWrap.append(btn);
  });
}

function chooseAnswer(choiceIndex) {
  if (answered) return;
  answered = true;

  const current = drill[index];
  const choiceButtons = Array.from(document.querySelectorAll(".choice"));
  choiceButtons.forEach((btn, i) => {
    btn.disabled = true;
    if (i === current.answer) btn.classList.add("correct");
  });

  if (choiceIndex === current.answer) {
    score += 1;
    feedback.textContent = `Correct. ${current.explain}`;
  } else {
    choiceButtons[choiceIndex].classList.add("wrong");
    feedback.textContent = `Incorrect. ${current.explain}`;
  }

  nextBtn.disabled = false;
}

function getRating(percent) {
  if (percent >= 88) return "Rating: Test-ready";
  if (percent >= 72) return "Rating: Competitive";
  if (percent >= 55) return "Rating: Progressing";
  return "Rating: Building fundamentals";
}

async function finishDrill() {
  stopTimer();
  const percent = Math.round((score / DRILL_SIZE) * 100);
  const section = QUESTIONS[selectedSection].title;
  const timeText = showTime(elapsed);

  scoreLine.textContent = `You scored ${score}/${DRILL_SIZE} (${percent}%).`;
  timeLine.textContent = `Time: ${timeText}`;
  gradeLine.textContent = getRating(percent);

  await saveHistory({
    section,
    score,
    percent,
    time: timeText,
    when: new Date().toISOString()
  });

  quizCard.classList.add("hidden");
  resultCard.classList.remove("hidden");
}

async function onRegister() {
  const username = authUsername.value.trim();
  const password = authPassword.value.trim();
  if (!username || !password) {
    setAuthMessage("Enter username and password.", true);
    return;
  }

  try {
    const data = await api("/api/register", {
      method: "POST",
      body: { username, password }
    });
    setSignedIn(data.username);
    setAuthMessage("Account created and signed in.");
    authPassword.value = "";
    await loadHistory();
  } catch (error) {
    setAuthMessage(error.message, true);
  }
}

async function onLogin() {
  const username = authUsername.value.trim();
  const password = authPassword.value.trim();
  if (!username || !password) {
    setAuthMessage("Enter username and password.", true);
    return;
  }

  try {
    const data = await api("/api/login", {
      method: "POST",
      body: { username, password }
    });
    setSignedIn(data.username);
    setAuthMessage("Logged in.");
    authPassword.value = "";
    await loadHistory();
  } catch (error) {
    setAuthMessage(error.message, true);
  }
}

async function onLogout() {
  try {
    await api("/api/logout", { method: "POST" });
  } catch {
    // Continue signout locally.
  }

  setSignedOut();
  setAuthMessage("Signed out.");
  setupCard.classList.remove("hidden");
  quizCard.classList.add("hidden");
  resultCard.classList.add("hidden");
}

registerBtn.addEventListener("click", onRegister);
loginBtn.addEventListener("click", onLogin);
logoutBtn.addEventListener("click", onLogout);

startBtn.addEventListener("click", startDrill);

nextBtn.addEventListener("click", async () => {
  if (!answered) return;
  index += 1;
  if (index >= DRILL_SIZE) {
    await finishDrill();
    return;
  }
  renderQuestion();
});

retryBtn.addEventListener("click", startDrill);

homeBtn.addEventListener("click", () => {
  resultCard.classList.add("hidden");
  quizCard.classList.add("hidden");
  setupCard.classList.remove("hidden");
});

sectionChips();
refreshSession();
