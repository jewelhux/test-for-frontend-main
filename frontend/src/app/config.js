const runtimeBaseUrl = window.__APP_CONFIG__?.API_BASE_URL;
const buildTimeBaseUrl = import.meta.env.VITE_API_BASE_URL;

export const API_BASE_URL = runtimeBaseUrl || buildTimeBaseUrl || "http://localhost:8000";
export const API_PREFIX = "/api";
