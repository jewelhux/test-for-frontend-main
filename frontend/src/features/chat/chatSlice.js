import { createSlice } from "@reduxjs/toolkit";

const initialState = {
  content: "",
  isStreaming: false,
  activeStream: "",
  error: ""
};

const chatSlice = createSlice({
  name: "chat",
  initialState,
  reducers: {
    startStream(state, action) {
      state.content = "";
      state.error = "";
      state.isStreaming = true;
      state.activeStream = action.payload;
    },
    appendChunk(state, action) {
      state.content += action.payload;
    },
    finishStream(state) {
      state.isStreaming = false;
      state.activeStream = "";
    },
    setChatError(state, action) {
      state.error = action.payload || "Streaming error";
      state.isStreaming = false;
      state.activeStream = "";
    },
    resetChat(state) {
      state.content = "";
      state.error = "";
      state.isStreaming = false;
      state.activeStream = "";
    }
  }
});

export const { startStream, appendChunk, finishStream, setChatError, resetChat } =
  chatSlice.actions;

export const chatReducer = chatSlice.reducer;
