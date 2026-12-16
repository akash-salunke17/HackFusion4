// OWNER D. fetch wrapper: adds JWT, unwraps {success,data,error,meta}, throws readable errors.
const BASE = import.meta.env.VITE_API_URL

export async function api(path, { method = 'GET', body, token, headers = {} } = {}) {
  const res = await fetch(BASE + path, {
    method,
    headers: { 'Content-Type': 'application/json', ...(token ? { Authorization: `Bearer ${token}` } : {}), ...headers },
    body: body ? JSON.stringify(body) : undefined,
  })
  const json = await res.json()
  if (!json.success) {
    const e = new Error(json.error?.message || 'Request failed')
    e.code = json.error?.code
    throw e
  }
  return json.data
}
