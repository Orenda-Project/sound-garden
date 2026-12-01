// The learner's own calendar day ("YYYY-MM-DD" on the phone's clock). A day in the app is the day the child sees,
// never the UTC date: in Karachi (UTC+5) a sitting at 02:00 belongs to that morning, not to the day before.
// Days stored before this file existed are UTC dates and are left alone (a night-time sitting can count once for two dates).
export function localDay(d = new Date()) {
  const p = n => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`;
}
