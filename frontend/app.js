const API_HEADERS = {
    'Content-Type': 'application/json',
};

function getLoggedInUser() {
    return localStorage.getItem('loggedInUser');
}

function showMessage(elementId, text, isError = false) {
    const element = document.getElementById(elementId);
    if (!element) return;

    element.innerText = text;
    element.style.color = isError ? '#c0392b' : '#2c3e50';
}

function validateAuth(email, password) {
    const msgEl = document.getElementById('loginMsg');
    showMessage('loginMsg', '');

    if (email === '' || password === '') {
        showMessage('loginMsg', 'Please fill all fields ❗', true);
        return false;
    }

    const emailPattern = /^[^ ]+@[^ ]+\.[a-z]{2,}$/;
    if (!email.match(emailPattern)) {
        showMessage('loginMsg', 'Enter valid email ❌', true);
        return false;
    }

    if (password.length < 5) {
        showMessage('loginMsg', 'Password must be at least 5 characters 🔐', true);
        return false;
    }

    return true;
}

async function signup() {
    const emailField = document.getElementById('email');
    const passwordField = document.getElementById('password');
    const email = emailField.value.trim();
    const password = passwordField.value.trim();

    if (!validateAuth(email, password)) {
        return;
    }

    const userId = encodeURIComponent(email);
    const payload = {
        name: '',
        email,
    };

    try {
        const response = await fetch(`/api/users/${userId}`, {
            method: 'POST',
            headers: API_HEADERS,
            body: JSON.stringify(payload),
        });

        const result = await response.json();
        if (!response.ok) {
            showMessage('loginMsg', result.error || 'Signup failed.', true);
            return;
        }

        localStorage.setItem('loggedInUser', email);
        showMessage('loginMsg', 'Signup successful ✅ Redirecting...');
        setTimeout(() => {
            window.location.href = 'dashboard.html';
        }, 800);
    } catch (error) {
        showMessage('loginMsg', 'Signup failed. Try again later.', true);
        console.error(error);
    }
}

async function login() {
    const emailField = document.getElementById('email');
    const passwordField = document.getElementById('password');
    const email = emailField.value.trim();
    const password = passwordField.value.trim();

    if (!validateAuth(email, password)) {
        return;
    }

    const userId = encodeURIComponent(email);

    try {
        const response = await fetch(`/api/users/${userId}`);
        const result = await response.json();

        if (!response.ok) {
            showMessage('loginMsg', result.error || 'Login failed.', true);
            return;
        }

        localStorage.setItem('loggedInUser', email);
        showMessage('loginMsg', 'Login successful ✅ Redirecting...');
        setTimeout(() => {
            window.location.href = 'dashboard.html';
        }, 800);
    } catch (error) {
        showMessage('loginMsg', 'Login failed. Try again later.', true);
        console.error(error);
    }
}

function logout() {
    localStorage.removeItem('loggedInUser');
    window.location.href = 'index.html';
}

async function saveMood(mood) {
    const notesElement = document.getElementById('notes');
    const notes = notesElement ? notesElement.value.trim() : '';
    const email = getLoggedInUser();

    if (!email) {
        showMessage('saveMsg', 'Please login first to save your mood.', true);
        return;
    }

    try {
        const response = await fetch('/api/moods', {
            method: 'POST',
            headers: API_HEADERS,
            body: JSON.stringify({
                mood,
                user_id: email,
                notes,
            }),
        });

        const result = await response.json();
        if (!response.ok) {
            showMessage('saveMsg', result.error || 'Could not save mood.', true);
            return;
        }

        showMessage('saveMsg', 'Mood saved successfully ✅');
        if (notesElement) {
            notesElement.value = '';
        }
    } catch (error) {
        showMessage('saveMsg', 'Unable to save mood. Try again later.', true);
        console.error(error);
    }
}

async function saveJournal() {
    const title = document.getElementById('journalTitle').value.trim();
    const content = document.getElementById('journalText').value.trim();
    const email = getLoggedInUser();

    if (!email) {
        showMessage('journalMsg', 'Please login first to save your journal.', true);
        return;
    }

    if (content === '') {
        showMessage('journalMsg', 'Please write something first!', true);
        return;
    }

    try {
        const response = await fetch('/api/journals', {
            method: 'POST',
            headers: API_HEADERS,
            body: JSON.stringify({
                title: title || 'Daily Journal',
                content,
                user_id: email,
            }),
        });

        const result = await response.json();
        if (!response.ok) {
            showMessage('journalMsg', result.error || 'Could not save journal entry.', true);
            return;
        }

        showMessage('journalMsg', 'Journal saved successfully ✅');
        document.getElementById('journalTitle').value = '';
        document.getElementById('journalText').value = '';
    } catch (error) {
        showMessage('journalMsg', 'Unable to save journal. Try again later.', true);
        console.error(error);
    }
}

async function loadDashboard() {
    const email = getLoggedInUser();
    if (!email) {
        window.location.href = 'index.html';
        return;
    }

    const profileEmail = document.getElementById('userEmail');
    if (profileEmail) {
        profileEmail.innerText = `Logged in as: ${email}`;
    }

    try {
        const response = await fetch(`/api/users/${encodeURIComponent(email)}`);
        if (!response.ok) {
            return;
        }

        const result = await response.json();
        if (result.name) {
            profileEmail.innerText = `Logged in as: ${result.name} (${email})`;
        }
    } catch (error) {
        console.error('Failed to load dashboard profile:', error);
    }
}
