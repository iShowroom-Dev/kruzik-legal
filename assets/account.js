/* No analytics, third-party scripts, URL credentials, or persistent sign-in. */
'use strict';
if (window.top !== window.self) {
  document.body.textContent = 'Open this account page directly: https://ishowroom-dev.github.io/kruzik-legal/delete-account/';
  throw Error('Account pages cannot run in an embedded frame.');
}
const copy = JSON.parse(document.getElementById('copy').textContent);
const form = document.getElementById('delete-form');
const email = document.getElementById('email');
const password = document.getElementById('password');
const confirm = document.getElementById('confirm');
const submit = document.getElementById('submit');
const reset = document.getElementById('reset');
const check = document.getElementById('check');
const message = document.getElementById('message');
const progress = document.getElementById('progress');
const api = 'https://europe-west1-kruzik-d6b51.cloudfunctions.net/';
const firebaseKey = 'AIzaSyA1aLyyb8l0s9rcZLA5Ar_gkXeYyAPvYFw'; // Public Firebase web configuration.
let busy = false, receipt = '', poll;
try { receipt = sessionStorage.getItem('kruzik.deletion.receipt') || ''; } catch {}
function setBusy(value) {
  busy = value; submit.disabled = value || !confirm.checked; reset.disabled = value; check.disabled = value;
  submit.textContent = value ? copy.working : copy.submit;
  form.setAttribute('aria-busy', String(value));
}
async function post(url, body, token) {
  const response = await fetch(url, { method: 'POST', credentials: 'omit', cache: 'no-store',
    headers: { 'Content-Type': 'application/json', ...(token ? { Authorization: 'Bearer ' + token } : {}) },
    body: JSON.stringify(body), signal: AbortSignal.timeout(60000) });
  const result = await response.json();
  if (!response.ok) { const error = Error('Request failed'); error.status = response.status; error.code = result.error?.message || result.error; throw error; }
  return result;
}
function showProgress(complete = false) {
  form.hidden = true; progress.hidden = false;
  document.getElementById('progress-title').textContent = complete ? copy.complete : copy.pending;
  document.getElementById('progress-description').textContent = complete ? copy.completeText : copy.pendingText;
  check.hidden = complete;
  if (complete) { clearInterval(poll); try { sessionStorage.removeItem('kruzik.deletion.receipt'); } catch {} }
}
async function checkStatus() {
  if (!receipt || busy) return;
  check.disabled = true;
  try { const result = await post(api + 'getAccountDeletionStatus', { receipt }); showProgress(result.status === 'complete'); message.textContent = ''; }
  catch (error) { message.textContent = error.status === 404 ? copy.receiptExpired : copy.statusUnavailable; }
  finally { check.disabled = false; }
}
confirm.addEventListener('change', () => setBusy(busy));
form.addEventListener('submit', async event => {
  event.preventDefault();
  if (busy || !confirm.checked || !form.reportValidity()) return;
  setBusy(true); message.textContent = '';
  try {
    const identity = await post('https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key=' + firebaseKey,
      { email: email.value.trim(), password: password.value, returnSecureToken: true });
    password.value = '';
    const result = await post(api + 'requestAccountDeletion', { confirm: true }, identity.idToken);
    receipt = result.receipt;
    try { sessionStorage.setItem('kruzik.deletion.receipt', receipt); } catch {}
    showProgress(); poll = setInterval(checkStatus, 30000);
  } catch (error) {
    if (error.code === 'TOO_MANY_ATTEMPTS_TRY_LATER') message.textContent = copy.throttle;
    else if (['INVALID_LOGIN_CREDENTIALS', 'INVALID_PASSWORD', 'EMAIL_NOT_FOUND', 'USER_DISABLED', 'AUTH_REQUIRED', 'RECENT_LOGIN_REQUIRED'].includes(error.code)) message.textContent = copy.credentials;
    else message.textContent = copy.error;
  } finally { password.value = ''; setBusy(false); }
});
reset.addEventListener('click', async () => {
  if (busy) return;
  if (!email.value.trim() || !email.reportValidity()) { message.textContent = copy.emailRequired; email.focus(); return; }
  setBusy(true); message.textContent = '';
  try {
    await post('https://identitytoolkit.googleapis.com/v1/accounts:sendOobCode?key=' + firebaseKey,
      { requestType: 'PASSWORD_RESET', email: email.value.trim() });
    message.textContent = copy.resetSent;
  } catch (error) { message.textContent = error.code === 'EMAIL_NOT_FOUND' ? copy.resetSent : error.code === 'TOO_MANY_ATTEMPTS_TRY_LATER' ? copy.throttle : copy.error; }
  finally { setBusy(false); }
});
check.addEventListener('click', checkStatus);
if (/^[a-f0-9]{64}$/.test(receipt)) { showProgress(); void checkStatus(); poll = setInterval(checkStatus, 30000); }
