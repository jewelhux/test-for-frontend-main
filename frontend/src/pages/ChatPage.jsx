import { useDispatch, useSelector } from "react-redux";

import { MarkdownStream } from "../components/MarkdownStream";
import { streamResponseThunk, stopStreamingThunk } from "../features/chat/chatThunks";

export const ChatPage = () => {
  const dispatch = useDispatch();
  const { content, isStreaming, activeStream, error } = useSelector((state) => state.chat);

  return (
    <section className="card chat-page">
      <h2>Чат</h2>
      <div className="chat-page__controls">
        <button type="button" disabled={isStreaming} onClick={() => dispatch(streamResponseThunk("table"))}>
          Получить таблицу
        </button>
        <button type="button" disabled={isStreaming} onClick={() => dispatch(streamResponseThunk("code"))}>
          Получить код
        </button>
        <button type="button" disabled={!isStreaming} onClick={() => dispatch(stopStreamingThunk())}>
          Прервать ответ
        </button>
      </div>
      {isStreaming ? <p>Поток: {activeStream}</p> : null}
      {error ? <p className="error-text">{error}</p> : null}
      <MarkdownStream content={content} />
    </section>
  );
};
