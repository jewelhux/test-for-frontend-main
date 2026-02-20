import { createSlice } from "@reduxjs/toolkit";

const storedAccess = localStorage.getItem("accessToken");
const storedRefresh = localStorage.getItem("refreshToken");
const storedUsername = localStorage.getItem("username");

const initialState = {
  accessToken: storedAccess || "",
  refreshToken: storedRefresh || "",
  username: storedUsername || "",
  status: "idle",
  error: ""
};

const authSlice = createSlice({
  name: "auth",
  initialState,
  reducers: {
    setAuthState(state, action) {
      const { access, refresh, username } = action.payload;
      state.accessToken = access;
      state.refreshToken = refresh;
      state.username = username;
      state.error = "";
      state.status = "succeeded";

      localStorage.setItem("accessToken", access);
      localStorage.setItem("refreshToken", refresh);
      localStorage.setItem("username", username);
    },
    setAccessToken(state, action) {
      state.accessToken = action.payload;
      localStorage.setItem("accessToken", action.payload);
    },
    setAuthStatus(state, action) {
      state.status = action.payload;
      if (action.payload === "loading") {
        state.error = "";
      }
    },
    setAuthError(state, action) {
      state.error = action.payload || "Unknown error";
      state.status = "failed";
    },
    clearAuthState(state) {
      state.accessToken = "";
      state.refreshToken = "";
      state.username = "";
      state.status = "idle";
      state.error = "";

      localStorage.removeItem("accessToken");
      localStorage.removeItem("refreshToken");
      localStorage.removeItem("username");
    }
  }
});

export const { setAuthState, setAccessToken, setAuthStatus, setAuthError, clearAuthState } =
  authSlice.actions;

export const authReducer = authSlice.reducer;
