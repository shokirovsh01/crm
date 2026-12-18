const state = {
  users: [],
  roles: [],
  profiles: [],
  courses: [],
  groups: [],
  mentorEnrollments: [],
  studentEnrollments: [],
  weeks: [],
  days: [],
  timetable: [],
  attendance: [],
  grades: [],
};

function showToast(message, type = "success") {
  const box = document.getElementById("toast-container");
  const item = document.createElement("div");
  item.className = `toast ${type}`;
  item.textContent = message;
  box.appendChild(item);
  setTimeout(() => item.remove(), 3200);
}

function getAccess() {
  return localStorage.getItem("access_token");
}

function getRefresh() {
  return localStorage.getItem("refresh_token");
}

function saveTokens(tokens) {
  localStorage.setItem("access_token", tokens.access_token);
  localStorage.setItem("refresh_token", tokens.refresh_token);
}

function clearTokens() {
  localStorage.removeItem("access_token");
  localStorage.removeItem("refresh_token");
}

async function tryRefreshToken() {
  const refresh = getRefresh();
  if (!refresh) return false;

  const res = await fetch("/auth/refresh", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ refresh_token: refresh }),
  });

  if (!res.ok) return false;
  const tokens = await res.json();
  saveTokens(tokens);
  return true;
}

async function api(url, method = "GET", body = null, retry = true) {
  const headers = { "Content-Type": "application/json" };
  const token = getAccess();
  if (token) headers["Authorization"] = `Bearer ${token}`;

  const res = await fetch(url, {
    method,
    headers,
    body: body ? JSON.stringify(body) : null,
  });

  if (res.status === 401 && retry && getRefresh()) {
    const refreshed = await tryRefreshToken();
    if (refreshed) return api(url, method, body, false);
    logout();
    throw new Error("Сессия истекла, войдите снова");
  }

  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new Error(data.detail || "Ошибка запроса");
  }
  return data;
}

// Auth tabs
document.querySelectorAll("[data-auth-tab]").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll("[data-auth-tab]").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    const tab = btn.dataset.authTab;
    document.getElementById("login-form").classList.toggle("hidden", tab !== "login");
    document.getElementById("register-form").classList.toggle("hidden", tab !== "register");
  });
});

// Login
document.getElementById("login-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  try {
    const tokens = await api("/auth/login", "POST", {
      phone_number: document.getElementById("login-phone").value.trim(),
      password: document.getElementById("login-password").value,
    });
    saveTokens(tokens);
    showToast("Добро пожаловать в CRM!");
    await openApp();
  } catch (err) {
    showToast(err.message, "error");
  }
});

// Register
document.getElementById("register-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  const phone = document.getElementById("reg-phone").value.trim();
  const password = document.getElementById("reg-password").value;
  try {
    await api("/auth/register", "POST", { phone_number: phone, password });
    showToast("Аккаунт создан! Теперь войдите");
    document.querySelector('[data-auth-tab="login"]').click();
    document.getElementById("login-phone").value = phone;
    document.getElementById("login-password").value = "";
  } catch (err) {
    showToast(err.message, "error");
  }
});

document.getElementById("refresh-token-btn").addEventListener("click", async () => {
  const ok = await tryRefreshToken();
  if (ok) showToast("JWT токены обновлены");
  else showToast("Не удалось обновить токен", "error");
});

function logout() {
  clearTokens();
  document.getElementById("app-screen").classList.add("hidden");
  document.getElementById("auth-screen").classList.remove("hidden");
}

document.getElementById("logout-btn").addEventListener("click", logout);

// Navigation
const pageInfo = {
  dashboard: ["Обзор", "Сводка по учебному центру"],
  courses: ["Курсы и группы", "Управление программами обучения и составом групп"],
  schedule: ["Расписание", "Недели, учебные дни и сетка занятий"],
  journal: ["Журнал и оценки", "Посещаемость и успеваемость студентов"],
  users: ["Пользователи и роли", "Учётные записи, права доступа и профили"],
};

window.switchView = function (view) {
  document.querySelectorAll(".nav-item").forEach((b) => {
    b.classList.toggle("active", b.dataset.view === view);
  });
  document.querySelectorAll(".view").forEach((v) => v.classList.add("hidden"));
  document.getElementById(`view-${view}`).classList.remove("hidden");
  document.getElementById("page-title").textContent = pageInfo[view][0];
  document.getElementById("page-subtitle").textContent = pageInfo[view][1];
};

document.querySelectorAll(".nav-item").forEach((btn) => {
  btn.addEventListener("click", () => switchView(btn.dataset.view));
});

document.getElementById("reload-all-btn").addEventListener("click", loadAllData);
document.getElementById("search-courses").addEventListener("input", renderCourses);
document.getElementById("search-groups").addEventListener("input", renderGroups);

function fillSelect(id, items, getLabel, emptyText = "Нет данных") {
  const el = document.getElementById(id);
  if (!items.length) {
    el.innerHTML = `<option value="">${emptyText}</option>`;
    return;
  }
  el.innerHTML = items.map((x) => `<option value="${x.id}">${getLabel(x)}</option>`).join("");
}

function findName(list, id, field, fallback = id) {
  const item = list.find((x) => x.id === id);
  return item ? item[field] : fallback;
}

function emptyRow(cols, text = "Пока нет записей") {
  return `<tr><td colspan="${cols}" class="empty-row">${text}</td></tr>`;
}

function statusBadge(status) {
  if (status === "active") return `<span class="badge badge-green">active</span>`;
  if (status === "pending") return `<span class="badge badge-amber">pending</span>`;
  if (status === "finished") return `<span class="badge badge-gray">finished</span>`;
  return `<span class="badge badge-gray">${status || "—"}</span>`;
}

function scoreBadge(score) {
  if (score >= 80) return `<span class="badge badge-green">${score}</span>`;
  if (score >= 50) return `<span class="badge badge-amber">${score}</span>`;
  return `<span class="badge badge-red">${score}</span>`;
}

async function loadAllData() {
  try {
    const [
      users,
      roles,
      profiles,
      courses,
      groups,
      mentorEnrollments,
      studentEnrollments,
      weeks,
      days,
      timetable,
      attendance,
      grades,
    ] = await Promise.all([
      api("/users"),
      api("/roles"),
      api("/profiles"),
      api("/courses"),
      api("/groups"),
      api("/mentor-enrollments"),
      api("/student-enrollments"),
      api("/weeks"),
      api("/days"),
      api("/timetable"),
      api("/attendance"),
      api("/grades"),
    ]);

    Object.assign(state, {
      users,
      roles,
      profiles,
      courses,
      groups,
      mentorEnrollments,
      studentEnrollments,
      weeks,
      days,
      timetable,
      attendance,
      grades,
    });

    renderAll();
  } catch (err) {
    showToast(err.message, "error");
  }
}

function renderCourses() {
  const q = document.getElementById("search-courses").value.trim().toLowerCase();
  const rows = state.courses.filter((c) => c.name.toLowerCase().includes(q));
  document.getElementById("courses-table").innerHTML = rows.length
    ? rows
        .map((c) => `<tr><td>#${c.id}</td><td><strong>${c.name}</strong></td><td>${Number(c.price).toLocaleString("ru-RU")}</td><td><button class="del-btn" onclick="delItem('/courses/${c.id}')">Удалить</button></td></tr>`)
        .join("")
    : emptyRow(4);
}

function renderGroups() {
  const q = document.getElementById("search-groups").value.trim().toLowerCase();
  const rows = state.groups.filter((g) => g.title.toLowerCase().includes(q));
  document.getElementById("groups-table").innerHTML = rows.length
    ? rows
        .map((g) => `<tr><td>#${g.id}</td><td><strong>${g.title}</strong></td><td>${findName(state.courses, g.course_id, "name")}</td><td>${g.classroom || "—"}</td><td>${statusBadge(g.status)}</td><td><button class="del-btn" onclick="delItem('/groups/${g.id}')">Удалить</button></td></tr>`)
        .join("")
    : emptyRow(6);
}

function renderAll() {
  // Stats
  document.getElementById("stat-courses").textContent = state.courses.length;
  document.getElementById("stat-groups").textContent = state.groups.length;
  document.getElementById("stat-users").textContent = state.users.length;
  document.getElementById("stat-timetable").textContent = state.timetable.length;

  // Dashboard tables
  const recentGroups = state.groups.slice(-5).reverse();
  document.getElementById("dash-groups-table").innerHTML = recentGroups.length
    ? recentGroups
        .map((g) => `<tr><td><strong>${g.title}</strong></td><td>${findName(state.courses, g.course_id, "name")}</td><td>${g.classroom || "—"}</td><td>${statusBadge(g.status)}</td></tr>`)
        .join("")
    : emptyRow(4, "Группы ещё не созданы");

  const recentGrades = state.grades.slice(-5).reverse();
  document.getElementById("dash-grades-table").innerHTML = recentGrades.length
    ? recentGrades
        .map((g) => `<tr><td>${findName(state.users, g.student, "phone_number")}</td><td>${findName(state.days, g.day_id, "data")}</td><td>${scoreBadge(g.score)}</td></tr>`)
        .join("")
    : emptyRow(3, "Оценок пока нет");

  // Selects
  fillSelect("group-course", state.courses, (c) => `${c.name} (${c.price})`, "Сначала создайте курс");
  fillSelect("enroll-student", state.users, (u) => `${u.phone_number} (#${u.id})`);
  fillSelect("enroll-student-group", state.groups, (g) => g.title);
  fillSelect("enroll-mentor", state.users, (u) => `${u.phone_number} (#${u.id})`);
  fillSelect("enroll-mentor-group", state.groups, (g) => g.title);
  fillSelect("week-group", state.groups, (g) => g.title);
  fillSelect("day-week", state.weeks, (w) => `${w.name} (${findName(state.groups, w.group_id, "title")})`);
  fillSelect("tt-group", state.groups, (g) => g.title);
  fillSelect("tt-day", state.days, (d) => `${d.data} (#${d.id})`);
  fillSelect("att-student", state.users, (u) => u.phone_number);
  fillSelect("att-day", state.days, (d) => `${d.data} (#${d.id})`);
  fillSelect("grade-student", state.users, (u) => u.phone_number);
  fillSelect("grade-day", state.days, (d) => `${d.data} (#${d.id})`);
  fillSelect("ur-user", state.users, (u) => u.phone_number);
  fillSelect("ur-role", state.roles, (r) => r.name);
  fillSelect("prof-user", state.users, (u) => u.phone_number);

  renderCourses();
  renderGroups();

  document.getElementById("student-enroll-table").innerHTML = state.studentEnrollments.length
    ? state.studentEnrollments
        .map((s) => `<tr><td>#${s.id}</td><td>${findName(state.users, s.student_id, "phone_number")}</td><td>${findName(state.groups, s.group_id, "title")}</td><td><button class="del-btn" onclick="delItem('/student-enrollments/${s.id}')">Удалить</button></td></tr>`)
        .join("")
    : emptyRow(4);

  document.getElementById("mentor-enroll-table").innerHTML = state.mentorEnrollments.length
    ? state.mentorEnrollments
        .map((m) => `<tr><td>#${m.id}</td><td>${findName(state.users, m.mentor_id, "phone_number")}</td><td>${findName(state.groups, m.group_id, "title")}</td><td><button class="del-btn" onclick="delItem('/mentor-enrollments/${m.id}')">Удалить</button></td></tr>`)
        .join("")
    : emptyRow(4);

  document.getElementById("weeks-table").innerHTML = state.weeks.length
    ? state.weeks
        .map((w) => `<tr><td>#${w.id}</td><td>${findName(state.groups, w.group_id, "title")}</td><td><strong>${w.name}</strong></td><td><button class="del-btn" onclick="delItem('/weeks/${w.id}')">Удалить</button></td></tr>`)
        .join("")
    : emptyRow(4);

  document.getElementById("days-table").innerHTML = state.days.length
    ? state.days
        .map((d) => `<tr><td>#${d.id}</td><td>${findName(state.weeks, d.week_id, "name")}</td><td>${d.data}</td><td><span class="badge badge-indigo">${d.type || "урок"}</span></td><td><button class="del-btn" onclick="delItem('/days/${d.id}')">Удалить</button></td></tr>`)
        .join("")
    : emptyRow(5);

  document.getElementById("timetable-table").innerHTML = state.timetable.length
    ? state.timetable
        .map((t) => `<tr><td>#${t.id}</td><td><strong>${findName(state.groups, t.group, "title")}</strong></td><td>${findName(state.days, t.day, "data")}</td><td><span class="badge badge-indigo">${t.start_time.slice(0, 5)} – ${t.end_time.slice(0, 5)}</span></td><td>${t.type || "—"}</td><td><button class="del-btn" onclick="delItem('/timetable/${t.id}')">Удалить</button></td></tr>`)
        .join("")
    : emptyRow(6);

  document.getElementById("attendance-table").innerHTML = state.attendance.length
    ? state.attendance
        .map((a) => {
          const st = !a.exists
            ? `<span class="badge badge-red">Пропуск</span>`
            : a.late
            ? `<span class="badge badge-amber">Опоздал</span>`
            : `<span class="badge badge-green">Был</span>`;
          return `<tr><td>#${a.id}</td><td>${findName(state.users, a.student, "phone_number")}</td><td>${findName(state.days, a.day, "data")}</td><td>${st}</td><td>${a.comment || "—"}</td><td><button class="del-btn" onclick="delItem('/attendance/${a.id}')">Удалить</button></td></tr>`;
        })
        .join("")
    : emptyRow(6);

  document.getElementById("grades-table").innerHTML = state.grades.length
    ? state.grades
        .map((g) => `<tr><td>#${g.id}</td><td>${findName(state.users, g.student, "phone_number")}</td><td>${findName(state.days, g.day_id, "data")}</td><td>${scoreBadge(g.score)}</td><td><button class="del-btn" onclick="delItem('/grades/${g.id}')">Удалить</button></td></tr>`)
        .join("")
    : emptyRow(5);

  document.getElementById("users-table").innerHTML = state.users.length
    ? state.users
        .map((u) => `<tr><td>#${u.id}</td><td><div class="user-cell"><span class="avatar-circle sm">${u.phone_number.slice(-2)}</span><span>${u.phone_number}</span></div></td><td><button class="del-btn" onclick="delItem('/users/${u.id}')">Удалить</button></td></tr>`)
        .join("")
    : emptyRow(3);

  document.getElementById("roles-table").innerHTML = state.roles.length
    ? state.roles
        .map((r) => `<tr><td>#${r.id}</td><td><span class="badge badge-indigo">${r.name}</span></td><td><button class="del-btn" onclick="delItem('/roles/${r.id}')">Удалить</button></td></tr>`)
        .join("")
    : emptyRow(3);

  document.getElementById("profiles-table").innerHTML = state.profiles.length
    ? state.profiles
        .map((p) => `<tr><td>#${p.id}</td><td>${findName(state.users, p.user_id, "phone_number")}</td><td><strong>${p.first_name} ${p.last_name}</strong></td><td>${statusBadge(p.status)}</td><td>${p.adress || "—"}</td><td><button class="del-btn" onclick="delItem('/profiles/${p.id}')">Удалить</button></td></tr>`)
        .join("")
    : emptyRow(6);
}

window.delItem = async function (url) {
  try {
    await api(url, "DELETE");
    showToast("Запись удалена");
    await loadAllData();
  } catch (err) {
    showToast(err.message, "error");
  }
};

function bindForm(id, getUrl, getBody, msg) {
  document.getElementById(id).addEventListener("submit", async (e) => {
    e.preventDefault();
    try {
      await api(getUrl(), "POST", getBody());
      e.target.reset();
      showToast(msg);
      await loadAllData();
    } catch (err) {
      showToast(err.message, "error");
    }
  });
}

bindForm("course-form", () => "/courses", () => ({
  name: document.getElementById("course-name").value.trim(),
  price: Number(document.getElementById("course-price").value),
}), "Курс создан");

bindForm("group-form", () => "/groups", () => ({
  title: document.getElementById("group-title").value.trim(),
  course_id: Number(document.getElementById("group-course").value),
  classroom: document.getElementById("group-classroom").value.trim() || null,
  status: document.getElementById("group-status").value || null,
  start_date: document.getElementById("group-start").value || null,
}), "Группа создана");

bindForm("student-enroll-form", () => "/student-enrollments", () => ({
  student_id: Number(document.getElementById("enroll-student").value),
  group_id: Number(document.getElementById("enroll-student-group").value),
}), "Студент записан");

bindForm("mentor-enroll-form", () => "/mentor-enrollments", () => ({
  mentor_id: Number(document.getElementById("enroll-mentor").value),
  group_id: Number(document.getElementById("enroll-mentor-group").value),
}), "Ментор назначен");

bindForm("week-form", () => "/weeks", () => ({
  group_id: Number(document.getElementById("week-group").value),
  name: document.getElementById("week-name").value.trim(),
}), "Неделя добавлена");

bindForm("day-form", () => "/days", () => ({
  week_id: Number(document.getElementById("day-week").value),
  data: document.getElementById("day-date").value,
  type: document.getElementById("day-type").value.trim() || null,
}), "День добавлен");

bindForm("timetable-form", () => "/timetable", () => ({
  group: Number(document.getElementById("tt-group").value),
  day: Number(document.getElementById("tt-day").value),
  start_time: document.getElementById("tt-start").value,
  end_time: document.getElementById("tt-end").value,
  type: document.getElementById("tt-type").value.trim() || null,
}), "Урок добавлен");

bindForm("attendance-form", () => "/attendance", () => ({
  student: Number(document.getElementById("att-student").value),
  day: Number(document.getElementById("att-day").value),
  exists: document.getElementById("att-exists").checked,
  late: document.getElementById("att-late").checked,
  comment: document.getElementById("att-comment").value.trim() || null,
}), "Посещаемость отмечена");

bindForm("grade-form", () => "/grades", () => ({
  student: Number(document.getElementById("grade-student").value),
  day_id: Number(document.getElementById("grade-day").value),
  score: Number(document.getElementById("grade-score").value),
}), "Оценка поставлена");

bindForm("role-form", () => "/roles", () => ({
  name: document.getElementById("role-name").value.trim(),
}), "Роль создана");

bindForm("user-role-form", () => "/user-roles", () => ({
  user: Number(document.getElementById("ur-user").value),
  role: Number(document.getElementById("ur-role").value),
}), "Роль назначена");

bindForm("profile-form", () => "/profiles", () => ({
  user_id: Number(document.getElementById("prof-user").value),
  first_name: document.getElementById("prof-first").value.trim(),
  last_name: document.getElementById("prof-last").value.trim(),
  status: document.getElementById("prof-status").value.trim() || null,
  birth_date: document.getElementById("prof-birth").value || null,
  adress: document.getElementById("prof-adress").value.trim() || null,
}), "Профиль создан");

async function openApp() {
  try {
    const me = await api("/auth/me");
    document.getElementById("current-user-phone").textContent = me.phone_number;
    document.getElementById("current-user-avatar").textContent = me.phone_number.slice(-2);
    document.getElementById("auth-screen").classList.add("hidden");
    document.getElementById("app-screen").classList.remove("hidden");
    await loadAllData();
  } catch {
    logout();
  }
}

if (getAccess()) {
  openApp();
}
