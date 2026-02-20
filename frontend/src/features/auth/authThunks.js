import { API_BASE_URL, API_PREFIX } from "../../app/config";
import { clearAuthState, setAccessToken, setAuthError, setAuthState, setAuthStatus } from "./authSlice";

export const loginThunk = ({ username, password }) => async (dispatch) => {
  dispatch(setAuthStatus("loading"));

  try {
    const response = await fetch(`${API_BASE_URL}${API_PREFIX}/auth/login`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ username, password })
    });

    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || "Login failed");
    }

    dispatch(
      setAuthState({
        access: data.access,
        refresh: data.refresh,
        username
      })
    );

    return { ok: true };
  } catch (error) {
    dispatch(setAuthError(error.message));
    return { ok: false, error: error.message };
  }
};

export const refreshAccessThunk = () => async (dispatch, getState) => {
  const { refreshToken } = getState().auth;
  if (!refreshToken) {
    dispatch(clearAuthState());
    return null;
  }

  try {
    const response = await fetch(`${API_BASE_URL}${API_PREFIX}/auth/refresh`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ refresh: refreshToken })
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || "Failed to refresh token");
    }

    dispatch(setAccessToken(data.access));
    return data.access;
  } catch {
    dispatch(clearAuthState());
    return null;
  }
};

export const logoutThunk = () => async (dispatch, getState) => {
  const { accessToken, refreshToken } = getState().auth;
  if (accessToken && refreshToken) {
    try {
      await fetch(`${API_BASE_URL}${API_PREFIX}/auth/logout`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${accessToken}`,
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          access: accessToken,
          refresh: refreshToken
        })
      });
    } catch {
      // No-op: tokens are cleared on client side regardless of server response.
    }
  }

  dispatch(clearAuthState());
};
