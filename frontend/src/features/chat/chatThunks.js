import { authorizedFetch } from "../../app/apiClient";
import { store } from "../../store/store";
import { appendChunk, finishStream, setChatError, startStream } from "./chatSlice";

let activeController = null;

const parseSseBlocks = (rawBlock) => {
  const lines = rawBlock.split("\n");
  const dataLines = lines.filter((line) => line.startsWith("data:"));
  if (!dataLines.length) {
    return null;
  }

  const payload = dataLines.map((line) => line.replace(/^data:\s?/, "")).join("\n");
  return JSON.parse(payload);
};

export const stopStreamingThunk = () => async (dispatch) => {
  if (activeController) {
    activeController.abort();
    activeController = null;
  }

  dispatch(finishStream());
};

export const streamResponseThunk = (streamType) => async (dispatch) => {
  const endpoint =
    streamType === "table" ? "/streaming/get-table-response" : "/streaming/get-code-response";

  if (activeController) {
    activeController.abort();
  }

  activeController = new AbortController();
  dispatch(startStream(streamType));

  try {
    const response = await authorizedFetch(store, endpoint, {
      method: "GET",
      signal: activeController.signal
    });

    if (!response.ok || !response.body) {
      const fallbackMessage = "Не удалось получить поток ответа";
      try {
        const data = await response.json();
        throw new Error(data.error || fallbackMessage);
      } catch {
        throw new Error(fallbackMessage);
      }
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder("utf-8");
    let buffer = "";

    while (true) {
      const { value, done } = await reader.read();
      if (done) {
        break;
      }

      buffer += decoder.decode(value, { stream: true });
      const blocks = buffer.split("\n\n");
      buffer = blocks.pop() || "";

      for (const block of blocks) {
        const parsed = parseSseBlocks(block);
        if (!parsed) {
          continue;
        }

        if (parsed.event === "end") {
          dispatch(finishStream());
          activeController = null;
          return;
        }

        if (parsed.event === "message") {
          dispatch(appendChunk(parsed.content || ""));
        }
      }
    }

    dispatch(finishStream());
  } catch (error) {
    if (error.name === "AbortError") {
      dispatch(finishStream());
      return;
    }
    dispatch(setChatError(error.message));
  } finally {
    activeController = null;
  }
};
