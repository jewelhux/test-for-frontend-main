import { API_BASE_URL, API_PREFIX } from "./config";
import { clearAuthState } from "../features/auth/authSlice";
import { refreshAccessThunk } from "../features/auth/authThunks";

export const authorizedFetch = async (store, endpoint, options = {}) => {
  const state = store.getState();
  const accessToken = state.auth.accessToken;

  const doRequest = async (token) => {
    return fetch(`${API_BASE_URL}${API_PREFIX}${endpoint}`, {
      ...options,
      headers: {
        ...(options.headers || {}),
        Authorization: `Bearer ${token}`
      }
    });
  };

  let response = await doRequest(accessToken);

  if (response.status === 401 || response.status === 403) {
    const refreshedToken = await store.dispatch(refreshAccessThunk());
    if (!refreshedToken) {
      store.dispatch(clearAuthState());
      return response;
    }

    response = await doRequest(refreshedToken);
  }

  return response;
};
