import { useEffect, useState } from "react";

import { authorizedFetch } from "../app/apiClient";
import { store } from "../store/store";

export const ProfilePage = () => {
  const [username, setUsername] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const loadProfile = async () => {
      const state = store.getState();
      const fallbackUsername = state.auth.username;
      if (!fallbackUsername) {
        setError("Пользователь не найден");
        setLoading(false);
        return;
      }

      const response = await authorizedFetch(store, `/user/get-user/${fallbackUsername}`);
      if (!response.ok) {
        setError("Не удалось получить данные пользователя");
        setLoading(false);
        return;
      }

      const data = await response.json();
      setUsername(data.username || fallbackUsername);
      setLoading(false);
    };

    loadProfile();
  }, []);

  return (
    <section className="card profile-page">
      <h2>Кабинет пользователя</h2>
      {loading ? <p>Загрузка...</p> : null}
      {!loading && error ? <p className="error-text">{error}</p> : null}
      {!loading && !error ? <p>username: {username}</p> : null}
    </section>
  );
};
